#include <linux/module.h>
#include <linux/kernel.h>
#include <linux/fs.h>
#include <linux/uaccess.h>
#include <linux/cred.h>
#include <linux/sched.h>
#include <linux/delay.h>

#include "perisai-gate.h"

static struct file_operations fops = {
    .open = device_open,
    .write = device_write,
    .release = device_release,
};

static int __init gate_init(void) {
    major_num = register_chrdev(0, DEVICE_NAME, &fops);
    
    if (major_num < 0) {
        printk(KERN_ALERT "[perisai-gate]: Failed to register a major number\n");
        return major_num;
    }

    printk(KERN_INFO "[perisai-gate]: Registered device with major number %d\n", major_num);
    return 0;
}

static void __exit gate_exit(void) {
    unregister_chrdev(major_num, DEVICE_NAME);
    printk(KERN_INFO "[perisai-gate]: Unregistered device\n");
}

static int device_open(struct inode *inodep, struct file *filep) {
    if (lock)
        return -EBUSY;
    
    lock++;

    printk(KERN_INFO "[perisai-gate]: Device opened\n");
    return 0;
}

static int device_release(struct inode *inodep, struct file *filep) {
    lock--;
    
    printk(KERN_INFO "[perisai-gate]: Device successfully closed\n");
    return 0;
} 

static ssize_t device_write(struct file *filep, const char *user, size_t len, loff_t *offset) {
    if (len != sizeof(user_t))
        return -EINVAL;
    
    for (int i = 0; i < sizeof(users) / sizeof(user_t); i++) {
        if (((user_t *)user)->uid == users[i].uid && strcmp(((user_t *)user)->username, users[i].username) == 0 &&
            check_hash(((user_t *)user)->password, users[i].password)) {
            switch_user(((user_t *)user)->uid);
            return 0;
        }
    }

    return -EINVAL;
}

static int check_hash(const char *password, const char *hash) {
    char *buf = kmalloc(strlen(password) * 2 + 1, GFP_KERNEL);
    if (buf == NULL) {
        return 0;
    }

    for (int i = 0; i < strlen(password); i++) {
        sprintf(buf + i * 2, "%02x", password[i]);
    }

    int ret = strcmp(buf, hash);
    kfree(buf);

    return ret == 0;
}

static int switch_user(size_t uid) {
    struct cred *c = prepare_creds();

    if (c == NULL) {
        return -EINVAL;
    }

    c->uid.val   = uid;
    c->gid.val   = uid;
    c->euid.val  = uid;
    c->egid.val  = uid;
    c->suid.val  = uid;
    c->sgid.val  = uid;
    c->fsuid.val = uid;
    c->fsgid.val = uid;

    if (commit_creds(c) < 0) {
        return -EINVAL;
    }

    return 0;
}

module_init(gate_init);
module_exit(gate_exit);

MODULE_LICENSE("GPL");
MODULE_AUTHOR("ocean");
MODULE_DESCRIPTION("simple linux kernel module by gpt :))");
MODULE_VERSION("1.0");
