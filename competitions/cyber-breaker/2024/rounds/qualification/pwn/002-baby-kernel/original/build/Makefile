# Specify the module name
obj-m += perisai-gate.o

# Kernel build directory: make KDIR=<KERNEL_BUILD_DIR> to build the module
KDIR := $(KDIR)

# Current directory
PWD := $(shell pwd)

# Kernel build rules
all:
	make -C $(KDIR) M=$(PWD) modules

clean:
	make -C $(KDIR) M=$(PWD) clean
