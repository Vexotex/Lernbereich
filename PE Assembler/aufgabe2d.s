.syntax unified
.global aufgabe2d
.text

aufgabe2d:	ldr r1, =0x20000000
			ldr r3, =0x20000100

restart:	adr r0, tab

loop: 		ldr r2, [r0], #4
			str r2, [r1], #4
			cmp r2, 0x0f0f0f0f
			beq restart
			cmp r1, r3
			beq ende
			b loop


ende: 		nop
			b ende

@data
tab: .word	0x11111111, 0x22222222, 0x33333333, 0x44444444, 0x55555555, 0x66666666, 0x77777777, 0x88888888, 0x99999999, 0xaaaaaaaa, 0x0f0f0f0f
