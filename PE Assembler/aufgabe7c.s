@ inhalt der Datei beispiel.s:

.syntax unified
.global aufgabe7c
.text
.equ GPIOC_ODR, 0x48000814		@ GPIOC: 0x48000800 + Offset: 0x14 fuer ODR
.equ GPIOB_IDR, 0x48000410		@ GPIOB: 0x48000400 + Offset: 0x10 fuer IDR
.equ TIMER, 0x6FFFF

aufgabe7c:	ldr r0, =GPIOC_ODR 	@ setze Outputregister
			ldr r7, =GPIOB_IDR	@ setze Inputregister

			ldr r8, [r7]		@ Inputregister einlesen und in r8 speichern
			ldr r1, =0xFFFF		@ start für Iterator
			ldr r2, =0x0		@ lade Endbedingung
			ldr r5, =0xFF00
			str r1, [r0]

loop:		add r1, 0xFFFFFFFF	@ addiere -1
			eor r6, r1, r5
			str r6, [r0]		@ speichere Zahl in Outputregister
			ldr r3, =0x0		@ starte Timer
			ldr r4, =TIMER		@ Endbedingung TIMER
			ldr r9, [r7]		@ Inputregister einlesen und in r8 speichern
			cmp r8, r9			@ Input Status mit aktuellem Status vergleichen
			mov r8, r9			@ Aktuellen Status fuer Interupt speichern
			bne interupt


counter:	add r3, 0x1			@ Zahle hoch fuer Zeitverzoegerung
			cmp r3, r4
			blt counter

			cmp r1, r2			@ schaue ob weiterzaehlen ider neu starten
			bgt loop
			b aufgabe6b

interupt:	ldr r9, [r7]		@ Ueberprüfe GPIOB_IDR nach Veraenderung
			cmp r8, r9
			mov r8, r9			@ Aktuellen Status fuer loop speichern
			bne loop
			b interupt
