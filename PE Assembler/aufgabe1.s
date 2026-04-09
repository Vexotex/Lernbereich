@ inhalt der Datei beispiel.s:

.syntax unified
.global aufgabe1
.text
aufgabe1: 	ldr r1, =0x20000000
			ldr r0, =0x11111111
			str r0, [r1], #4	@ Inkrementierung von r1 nach Ausführung
			ldr r0, =0x22222222
			str r0, [r1], #4
			ldr r0, =0x33333333
			str r0, [r1], #4
			ldr r0, =0x00000000
			str r0, [r1]


			@ Ende des Programms
			@ Stop durch Endlos - Schleife
ende: 		nop
			b ende
