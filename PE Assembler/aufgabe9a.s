@ inhalt der Datei beispiel.s:

.syntax unified
.global Aufgabe9a
.text
.equ GPIOC_ODR, 0x48000814		@ GPIOC: 0x48000800 + Offset: 0x14 fuer ODR
.equ GPIOB_IDR, 0x48000410		@ GPIOB: 0x48000400 + Offset: 0x10 fuer IDR
.equ TIMER, 0x6FFFF

Aufgabe9a:	ldr r0, =GPIOC_ODR	@ setzte Output Register
			ldr r1, =GPIOB_IDR	@ setzte Input Register
			ldr r2, [r1]		@ Ursprungszustand Inputregister einlesen
			ldr r4, =0x00FF		@ XODER-Maske

			
Zustand1:	ldr r3, [r1]		@ Inputregister einlesen
			cmp r3, r2			@ Input Status mit aktuellem Status vergleichen
			mov r3, r2			@ Aktuellen Status fuer Interupt speichern
			bne Zustand2

			bl Prog1
			b Zustand1

Zustand2:	ldr r3, [r1]		@ Inputregister einlesen
			cmp r3, r2			@ Input Status mit aktuellem Status vergleichen
			mov r3, r2			@ Aktuellen Status fuer Interupt speichern
			bne Zustand1
			
			bl Prog2
			b Zustand2



Prog1:			
			bx lr
loop1:		



Timer1:			



Prog2:		ldr r5, =0x1 		@ Start fuer Iterrator
			ldr r6, =0x8000		@ Endbedingung
loop2:		eor r7, r5, r4		@ Invertirung der LEDs			
			str r7, [r1]		@ Wert in den Output speichern
			cmp r5, r6
			beq Prog2			@ wenn Endbedingung erfuellt fang neu an 

			lsl r6, #1			@ lauf einen weiter
			b loop2				
			bx lr

Timer2:
