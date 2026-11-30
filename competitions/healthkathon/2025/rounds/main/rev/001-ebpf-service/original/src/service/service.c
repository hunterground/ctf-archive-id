#include <linux/bpf.h>
#include <linux/if_ether.h>
#include <linux/ip.h>
#include <linux/udp.h>
#include <linux/in.h> 
#include <linux/types.h>
#include <linux/stddef.h> 
#include <bpf/bpf_helpers.h>

#define CHECK_FIRST_LAST(a, b, c, d)   (((a) != (c)) && ((b) != (d)))
#define ABS_DIFF(x, y)                (((x) > (y)) ? ((x) - (y)) : ((y) - (x)))
#define TOO_CLOSE(x, y)               ((__s32)(ABS_DIFF((x), (y))) <= 0xb0)
#define DUP_CHECK(val1, val2)         ((val1) == (val2))
#define IS_ODD(x)                     ((x) & 1)
#define DOUBLE_AND_SUM(x)             (((((x) * 2) % 10) + ((((x) * 2) / 10) % 10)))
#define ADD_TO_SUM(sum, val)          ((sum) += (val))
#define RETURN_IF(cond, val)          do { if (cond) return (val); } while (0)

#define MAX_STR_LEN 50

struct { 
    __uint(type, BPF_MAP_TYPE_ARRAY); 
    __uint(max_entries, 256); 
    __type(key, __u32); 
    __type(value, char[MAX_STR_LEN]);
} my_flag SEC(".maps");

static int flag(struct ethhdr *eth, struct iphdr *ip, struct udphdr *udp, void *data_end, char *payload)
{
    __u32 key = 0;
    const char *reply = bpf_map_lookup_elem(&my_flag, &key);
    if (!reply) {
        bpf_printk("Failed to find reply in map\n");
        return XDP_PASS;
    }

    /* Ensure payload area is inside packet */
    if (payload + MAX_STR_LEN > (char *)data_end)
        return XDP_PASS;

    /* copy reply into payload */
    __builtin_memcpy(payload, reply, MAX_STR_LEN);

    /* Swap MAC addresses */
    unsigned char tmp_mac[ETH_ALEN];
    __builtin_memcpy(tmp_mac, eth->h_source, ETH_ALEN);
    __builtin_memcpy(eth->h_source, eth->h_dest, ETH_ALEN);
    __builtin_memcpy(eth->h_dest, tmp_mac, ETH_ALEN);

    /* Swap IP addresses */
    __be32 tmp_ip = ip->saddr;
    ip->saddr = ip->daddr;
    ip->daddr = tmp_ip;

    /* Swap UDP ports: preserve the original client source port as the reply destination */
    __be16 tmp_port = udp->source;
    udp->source = udp->dest;
    udp->dest = tmp_port;

    /* Optional: if you really need to randomize source port (not recommended for NATed clients),
       do: udp->source = __builtin_bswap16((__u16)(10000 + (bpf_get_prandom_u32() % 10001)));
       but DON'T change udp->dest. */

    /* Fix lengths (host -> network order for dynamic values) */
    __u16 udp_len = (sizeof(struct udphdr) + MAX_STR_LEN);
    __u16 ip_len  = (ip->ihl * 4) + udp_len; /* use ip->ihl in bytes */

    udp->len = __builtin_bswap16(udp_len);
    ip->tot_len = __builtin_bswap16(ip_len);

    /* Reset checksums */
    udp->check = 0;
    ip->check = 0;

    /* Recompute IP header checksum using ihl (words = ihl/2) */
    unsigned long csum = 0;
    unsigned short *ptr = (unsigned short *)ip;
    int ihl_words = (ip->ihl * 4) / 2; /* ip->ihl is in 32-bit words; *4 => bytes, /2 => 16-bit words */

    /* safety: ensure we don't read beyond header - you already checked ip header exist earlier */
    for (int i = 0; i < ihl_words; i++) {
        csum += *ptr++;
    }
    /* fold 32-bit to 16-bit */
    while (csum >> 16)
        csum = (csum & 0xffff) + (csum >> 16);

    ip->check = (~csum) & 0xffff;

    bpf_printk("Flag sent from %pI4 to %pI4 port %u\n", &ip->saddr, &ip->daddr, (__u32) __builtin_bswap16(udp->dest));
    return XDP_TX;
}

static __u64 compute(const __u8 *input, __u64 len)
{
    __u32 sum = 0;

    RETURN_IF(CHECK_FIRST_LAST(input[0], input[len - 1], 0x3f, 0xb1), 0);

    int last = 0;

    for (int i = 0; i < len; i++) {
        int dup = 0;
        int tmp = input[i];

        if (i != 0) {
            RETURN_IF(TOO_CLOSE(last, tmp), 2);
        }

        for (int j = 0; j < i; j++) {
            if (DUP_CHECK(tmp, input[j])) {
                dup = 1;
                RETURN_IF(dup, 1);
            }

            if (!dup) {
                if (IS_ODD(i)) {
                    __s64 tmp2 = DOUBLE_AND_SUM(tmp);
                    ADD_TO_SUM(sum, tmp2);
                    last = tmp;
                } else {
                    ADD_TO_SUM(sum, tmp);
                    last = tmp;
                }
            }
        }
    }

    return sum;
}

SEC("xdp")
int service(struct xdp_md *ctx)
{
    void *data = (void *)(long)ctx->data;
    void *data_end = (void *)(long)ctx->data_end;
    struct ethhdr *eth = data;

    if ((void *)eth + sizeof(*eth) <= data_end)
    {

        struct iphdr *ip = data + sizeof(*eth);
        if ((void *)ip + sizeof(*ip) <= data_end)
        {

            if (ip->protocol == IPPROTO_UDP)
            {

                struct udphdr *udp = (void *)ip + sizeof(*ip);
                if ((void *)udp + sizeof(*udp) <= data_end)
                {
                    __u64 u_dest = __constant_htons(udp->dest);
                    __u64 u_src = __constant_htons(udp->source);
                    if (u_dest == 0xc3f4 && u_src == 0x0cb0) {
                        unsigned char *payload = (unsigned char *)(udp + 1);
                        // Check bounds (example: ensure 8 bytes available)
                        if ((void *)payload + 50 <= data_end)
                        { 
                            __u64 checksum = compute(payload, 50);

                            if (checksum != 0 && checksum > 13337) {
                                if (checksum % 10 == 0){
                                    return flag(eth, ip, udp, data_end, (char *)payload);
                                } else {
                                    return XDP_PASS;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return XDP_PASS;
}

char _license[] SEC("license") = "GPL";
