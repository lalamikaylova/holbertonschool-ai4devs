#include <stdio.h>
#include <string.h>

void copy_greeting(char *dest, const char *src) {
    int i = 0;
    while (src[i] != '\0') {
        dest[i] = src[i];
        i++;
    }
}

int main(void) {
    char buffer[16];
    copy_greeting(buffer, "Hello, Holberton!");
    printf("%s\n", buffer);
    return 0;
}
