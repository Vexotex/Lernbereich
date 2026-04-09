@ inhalt der Datei beispiel.s:

.syntax unified
.global aufgabe6b
.text
.equ GPIOC_ODR, 0x48000814		@ GPIOC: 0x48000800 + Offset: 0x14 fuer ODR
.equ TIMER, 0xFFFFF

aufgabe6b:	ldr r0, =GPIOC_ODR 	@ setze Outputregister
			ldr r1, =0xFF		@ start für Iterator
			ldr r2, =0x0	@ lade Endbedingung
			ldr r5, =0x0
			str r1, [r0]

loop:		add r1, 0xFFFFFFFF	@ addiere -1
			mvn r5, r1
			lsl r5, r5, #8
			orr r6, r1, r5
			str r6, [r0]		@ speichere Zahl in Outputregister
			ldr r3, =0x0		@ starte Timer
			ldr r4, =TIMER		@ Endbedingung TIMER

counter:	add r3, 0x1			@ Zahle hoch fuer Zeitverzoegerung
			cmp r3, r4
			blt counter

			cmp r1, r2			@ schaue ob weiterzaehlen ider neu starten
			bgt loop
			b aufgabe6b
