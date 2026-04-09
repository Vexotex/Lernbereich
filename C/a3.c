int ANZAHL = 128;

char *pe_ptr = (char *)0x3600;
int main() {
  char array[ANZAHL];
  for (int i = ANZAHL; i > 0; i--) {
    *pe_ptr = array[i - 1];
    pe_ptr++;
  }
}
