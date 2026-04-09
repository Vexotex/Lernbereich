#include <stdlib.h>

char MASK = 0x80;
char *inputAddr = (char *)0x02078;

int STRUCTS = 100;
typedef struct {
  char wert_1;
  char wert_2;
  char wert_3;
} Messfeld;

int main() {
  char alt = *inputAddr;
  char neu;
  char counter = 0;

  Messfeld *ptrMess = (Messfeld *)malloc(STRUCTS * sizeof(Messfeld));
  while (counter > STRUCTS) {
    if ((*inputAddr & MASK) == (alt & MASK))
      continue;

    alt = neu;
    ptrMess->wert_1 = neu;
    ptrMess->wert_2 = (neu & 0x7F) >> 3;
    if ((neu & 0x04) == 0x04)
      ptrMess->wert_3 = 0x7F;
    else
      ptrMess->wert_3 = 0x80;

    ptrMess++;
  }

  free(ptrMess);
}
