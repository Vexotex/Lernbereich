@ inhalt der Datei beispiel.s:

.syntax unified
.global aufgabe3
.text

aufgabe3:	adr r0, a			@ Zeiger fuer Tabelle a
			adr r1, b			@ Zeiger fuer Tabelle b
			ldr r5, =0x20000000	@ Zeiger für Ergebnisse
			ldr r6, =0x0		@ counter
			ldr r7, =0x00000007 @ counter limit

loop:		ldr r2, [r0], #4	@ Lade Wert aus tabelle "a" in r2 und inkrementiere r0
			ldr r3, [r1], #4	@ Lade Wert aus tabelle "b" in r3 und inkrementiere r1
			add r4, r2, r3		@ addiere r2 und r3, dann speichere in r4
			str r4, [r5], #4	@ speichere das ergebnis an speicherstelle r5 und inkremetiere r5

			cmp r6, r7
			beq ende
			add r6, #1
			b loop

ende: 		nop
			b ende

@data
a: .word 0x00000000, 0xffffffff, 0x7fffffff, 0x80000000, 0xffffffff, 0x88888882, 0x00000005
b: .word 0x00000010, 0xfffffffe, 0x7ffffff0, 0x80000001, 0x00000001, 0x88888883, 0x1111111a
