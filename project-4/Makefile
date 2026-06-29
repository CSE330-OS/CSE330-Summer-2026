obj-m += kmod.o
kmod-y += kmod-main.o kmod-ioctl.o
ccflags-y += -Wno-error=implicit-function-declaration -Wno-error=unused-variable -Wno-error=missing-prototypes -Wno-error=unused-result

all:
	make -C /lib/modules/$(shell uname -r)/build M=$(PWD) modules

clean:
	make -C /lib/modules/$(shell uname -r)/build M=$(PWD) clean

install:
	insmod kmod.ko
remove: 
	rmmod kmod
