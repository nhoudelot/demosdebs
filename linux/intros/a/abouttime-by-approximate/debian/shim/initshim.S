/*
 * Empty _init function for the About Time executable.
 *
 * approximate_about_time.elf was linked in 2008 without crti.o: its DT_INIT
 * entry and its __libc_csu_init code call _init through the PLT, and the
 * dynamic linker used to resolve it to the _init exported by libc.so.6.
 * glibc no longer exports _init, so the intro stopped at startup with
 * "symbol lookup error: undefined symbol: _init". The launcher preloads
 * this library, which provides an _init that does nothing.
 *
 * Written by Claude Opus 5.5 <noreply@anthropic.com>, reviewed by Nicolas HOUDELOT.
 */
	.text
	.globl	_init
	.type	_init, @function
_init:
	ret
	.size	_init, .-_init

	.section .note.GNU-stack,"",@progbits
