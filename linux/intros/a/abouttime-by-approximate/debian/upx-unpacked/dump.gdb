# Stop approximate_about_time.elf when the UPX stub opens the dynamic
# linker: the executable is then fully unpacked in memory, and ld.so has
# not relocated anything yet. Dump the unpacked image (both PT_LOAD
# segments, up to the end of the file part of the data segment), then
# kill the process.
# usage: gdb -q -batch -x dump.gdb ./approximate_about_time.elf
# then:  python3 rebuild.py img.bin 0x8048000 approximate_about_time.elf
# Written by Claude Opus 5.5 <noreply@anthropic.com>, reviewed by Nicolas HOUDELOT.
set pagination off
set confirm off
set disable-randomization on
catch syscall open openat
commands
  silent
end
run
while 1
  if $_streq((char*)$ebx, "/lib/ld-linux.so.2")
    loop_break
  end
  if $_streq((char*)$ecx, "/lib/ld-linux.so.2")
    loop_break
  end
  continue
end
dump binary memory img.bin 0x8048000 0x807e000
kill
