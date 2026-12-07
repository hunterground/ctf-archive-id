#ifndef BACKDOOR_H
#define BACKDOOR_H

#include <linux/fs.h>

#define DEVICE_NAME "perisai-gate"

static int major_num;
static int lock = 0;

typedef struct {
    size_t uid;
    char *username;
    char *password;
} user_t;

static user_t users[] = {
    { 1337, "admin", "6d3238684e797a6a747841576b41356230366f447459" },
    { 7331, "guest", "50517276763355496d65442f5748412b42466879413d" },
};

static int device_open(struct inode *, struct file *);
static int device_release(struct inode *, struct file *);
static ssize_t device_write(struct file *, const char *, size_t, loff_t *);
static int switch_user(size_t);
static int check_hash(const char *, const char *);

#endif // BACKDOOR_H
