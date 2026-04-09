@ inhalt der Datei beispiel.s:

.syntax unified
.global aufgabe5
.text
.equ MAX, 0x7FFFFFFF
.equ STEP, 0xF

aufgabe5:	ldr r0, =0x20000000		@ Speicher-register einrichten
			ldr r1, =#1				@ iterator
			ldr r2, =#0				@ Summenregister
			ldr r4, =MAX
loop:		adds r2, r1				@ Aufsummieren
			bvs fehler				@ branch wenn Overflow
			add r1, STEP			@ iterieren
			cmp r1, r4				@ mit MAX vergleichen
			ble loop				@ wenn MAX nicht erreicht loop weiter
			str r2, [r0]			@ ergebnis speichern

ende: 		nop
			b ende

fehler:		ldr r3, =0xFFFF			@ Fehlercode laden
			str r3, [r0]			@ Fehlercode in Ergebnis speichern
			b ende
