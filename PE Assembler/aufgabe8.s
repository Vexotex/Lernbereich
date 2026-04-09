@ inhalt der Datei beispiel.s:

.syntax unified
.global aufgabe8
.text
.equ GPIOC_ODR, 0x48000814		@ GPIOC: 0x48000800 + Offset: 0x14 fuer ODR
.equ TIMER, 0xFFFFF

aufgabe8:	ldr r0, =GPIOC_ODR 	@ setze Outputregister
			ldr r1, =0x00FF		@ start für Lauflicht
			ldr r2, =0x8000		@ lade Endbedingung
			ldr r5, =0xFF00
			str r1, [r0]
			ldr r6, =0x1


loop:		eor r7,	r6, r1		@ r6 und r1 eor um eine LED anzuschalten
			str r7, [r0]
			lsl r6, r6, #1		@ Led Auswahl um ein Bit nach links verschieben
			ldr r3, =0x0		@ starte Timer
			ldr r4, =TIMER		@ Endbedingung TIMER

counter:	add r3, 0x1			@ Zahle hoch fuer Zeitverzoegerung
			cmp r3, r4
			blt counter

			cmp r7, r2			@ schaue ob weiterzaehlen oder neu starten
			blt loop
			b aufgabe8
