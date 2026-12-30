# Clean-room NostalgiaBIOS System Shell Makefile (freestanding MIPS R3000A C)
# Produces shell_data.o compatible with OpenBIOS's _binary_shell_bin_start/end symbols.

PREFIX ?= mipsel-none-elf
FORMAT ?= elf32-tradlittlemips
CC      = $(PREFIX)-gcc
OBJCOPY = $(PREFIX)-objcopy

CFLAGS  = -march=mips1 -mabi=32 -EL -fno-pic -mno-abicalls -fno-stack-protector \
          -nostdlib -ffreestanding -fno-builtin -fno-strict-aliasing \
          -ffunction-sections -fdata-sections -fomit-frame-pointer -Os -Wall

LDFLAGS = -nostdlib -static -Wl,--gc-sections -Tshell.ld -Wl,--oformat=$(FORMAT)

OBJS = crt0.o cdrom.o sio0.o main.o

all: shell_data.o

crt0.o: crt0.s
	$(CC) $(CFLAGS) -c -o $@ $<

%.o: %.c hw.h font8x8.h
	$(CC) $(CFLAGS) -c -o $@ $<

shell.elf: $(OBJS) shell.ld
	$(CC) $(OBJS) $(LDFLAGS) -o $@

shell.bin: shell.elf
	$(OBJCOPY) -O binary $< $@

shell_data.o: shell.bin
	$(OBJCOPY) -I binary --set-section-alignment .data=4 \
	  --rename-section .data=.rodata,alloc,load,readonly,data,contents \
	  -O $(FORMAT) -B mips $< $@

clean:
	rm -f $(OBJS) shell.elf shell.bin shell_data.o

.PHONY: all clean
