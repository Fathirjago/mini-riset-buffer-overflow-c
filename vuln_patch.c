#include <string.h>
#include <stdio.h>
#include <stdlib.h>

void fun(char *name, char *cmd);

int main() {
    char name[200];
    printf("What is your name?\n");
    fflush(stdout);

    fgets(name, sizeof(name), stdin);
    name[strcspn(name, "\n")] = 0;

    fun(name, "uname");
    return 0;
}

void fun(char *name, char *cmd) {
    char c[10];
    char buffer[10];
    printf("Alamat buffer: %p\n", (void *)buffer);
    snprintf(c, sizeof(c), "%s", cmd);
    snprintf(buffer, sizeof(buffer), "%s", name);

    printf("Goodbye, %s!\n", buffer);
    fflush(stdout);
    system(c);
}
