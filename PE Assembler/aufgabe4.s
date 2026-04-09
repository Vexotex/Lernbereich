@ inhalt der Datei beispiel.s:

.syntax unified
.global aufgabe4
.text

aufgabe4:	ldr r0, =0x20000000		@ Zeiger einrichten
			adr r1, zahl2
			adr r2, count


			ldr r4, [r1, #-4]!		@ Werte aus data einlesen
			ldr r5, [r2, #-4]!

			adds r4, r5				@ Niedrigwertigstes Datenwort addieren
			str r4, [r0, #4]!		@ Ergebnis an Stelle r0 + 8 Byte speichern

			ldr r4, [r1, #-4]!			@ Nächste Werte aus Data einlesen
			ldr r5, [r2, #-4]!

			adc r4, r5
			str r4, [r0, #-4]

ende: 		nop
			b ende

@data
zahl1:		.word 0x0182a024, 0x81c2348f
zahl2:		.word 0x02c08300, 0xf19310c0
count:  	.word 0x1
