.syntax unified
.global aufgabe2b
.text

aufgabe2b:	adr r0, tab
			ldr r1, =0x20000000

loop: 		ldr r2, [r0], #4
			cmp r2, #0
			beq ende
			str r2, [r1], #4
			b loop


ende: 		nop
			b ende

@data
tab: .word	0x11111111, 0x22222222, 0x33333333, 0x44444444, 0x55555555, 0x66666666, 0x77777777, 0x88888888, 0x99999999, 0xaaaaaaaa, 0x00000000
