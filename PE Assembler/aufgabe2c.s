.syntax unified
.global aufgabe2c
.text

aufgabe2c:	adr r0, tab
			ldr r1, =0x20000000

loop: 		ldr r2, [r0], #4
			str r2, [r1], #4
			cmp r2, 0x0f0f0f0f
			beq ende
			b loop


ende: 		nop
			b ende

@data
tab: .word	0x11111111, 0x22222222, 0x33333333, 0x44444444, 0x55555555, 0x66666666, 0x77777777, 0x88888888, 0x99999999, 0xaaaaaaaa, 0x0f0f0f0f
