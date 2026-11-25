# Stop ephemerafinal32bit when the UPX stub opens the dynamic linker: the
# executable is then fully unpacked in memory, and ld.so has not relocated
# anything yet. Dump the unpacked image, then kill the process.
# usage: gdb -q -batch -x dump.gdb ./ephemerafinal32bit
# then:  python3 rebuild.py img.bin 0x8048000 ephemerafinal32bit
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
dump binary memory img.bin 0x8048000 0x819e000
kill
