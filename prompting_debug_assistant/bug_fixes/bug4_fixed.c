#include <stdio.h>
#include <string.h>

void copy_greeting(char *dest, size_t dest_size, const char *src) {
    if (dest == NULL || dest_size == 0) {
        return;
    }
    size_t i = 0;
    while (src[i] != '\0' && i + 1 < dest_size) {
        dest[i] = src[i];
        i++;
    }
    dest[i] = '\0';
}

int main(void) {
    char buffer[32];
    copy_greeting(buffer, sizeof(buffer), "Hello, Holberton!");
    printf("%s\n", buffer);
    return 0;
}
