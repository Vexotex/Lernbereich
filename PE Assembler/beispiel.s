@ inhalt der Datei beispiel.s:

.syntax unified
.global beispiel
.text
beispiel: 	ldr r0, =0x20000000
			ldr r1, =0x11111111
			ldr r2, =0x22222222
			mov r1, r2
			str r2, [r0]
			@ Ende des Programms
			@ Stop durch Endlos - Schleife
ende: 		nop
			b ende
