flg = "JU7UR_P30KR4_!S_FUN_bU7_N07_tH3_eX4M_7hO"

seg1 = flg[0:11]
seg2 = flg[11:15]
seg3 = flg[15:23]
seg4 = flg[23:27] + flg[28:32]
seg5 = flg[32:40]

def enc1():
    ord_arr = [ord(i) for i in seg1]
    bytes_arr = [(i ^ 0x69 ^ 0x96).to_bytes(1, "little") for i in ord_arr]
    print(int.from_bytes(b"".join(bytes_arr), "little"))

def enc2():
    ord_arr = [ord(i) for i in seg2[::-1]]
    bytes_arr = [((i << 8) - 66).to_bytes(2, "big") for i in ord_arr]
    print(int.from_bytes(b"".join(bytes_arr), "big"))

def enc3():
    ord_arr = [ord(i) for i in seg3]
    bytes_arr = [((((ord_arr[i] << 8) + ord_arr[i+1]) << 1) | 1).to_bytes(2, "big") for i in range(0, len(ord_arr), 2)]
    print(int.from_bytes(b"".join(bytes_arr), "little"))

def enc4():
    ord_arr = [ord(i) for i in seg4]
    bytes_arr = []
    for i in range(0, len(ord_arr), len(ord_arr) // 2):
        p1 = ord_arr[i+3] << 24
        p2 = ord_arr[i+2] << 16
        p3 = ord_arr[i+1] << 8
        fin = p1 + p2 + p3 + ord_arr[i]
        fin = fin >> 8
        fin = "".join(['1' if c == '0' else '0' for c in bin(fin)[2:].rjust(32, '0')])
        fin = int(fin, 2)
        bytes_arr.append(fin.to_bytes(4, "little"))
    print(int.from_bytes(b"".join(bytes_arr), "little"))

def enc5():
    ord_arr = [ord(i) for i in seg5]
    enc_int = 0
    for i in range(len(ord_arr)-1, -1, -1):
        enc_int += ord_arr[i] << (8*i)
    enc_bin = bin(enc_int)[2:].rjust(64, '0')
    print(int(enc_bin[::-1], 2))

if __name__ == "__main__":
    display = seg1 + seg2 + seg3 + flg[23:27] + "_" + flg[28:32] + seg5
    assert display == flg, display
    enc1(); enc2(); enc3(); enc4(); enc5()