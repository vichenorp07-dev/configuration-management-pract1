/*
 * Вывод уникальных идентификаторов по правилам C/C++/Java.
 * Идентификатором считается последовательность:
 * [A-Za-z_][A-Za-z0-9_]*
 *
 * Вывод сортируется лексикографически и не содержит повторов.
 * Такой способ соответствует примеру из задания, где в результат
 * попадают слова из исходного текста, включая строковые литералы.
 */

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char **items;
    size_t size;
    size_t capacity;
} StringList;

static int is_ident_start(int c)
{
    return isalpha((unsigned char)c) || c == '_';
}

static int is_ident_char(int c)
{
    return isalnum((unsigned char)c) || c == '_';
}

static void die(const char *message)
{
    perror(message);
    exit(EXIT_FAILURE);
}

static void add_identifier(StringList *list, const char *word)
{
    if (list->size == list->capacity) {
        size_t new_capacity = list->capacity == 0 ? 64 : list->capacity * 2;
        char **new_items = realloc(list->items, new_capacity * sizeof(*new_items));

        if (new_items == NULL) {
            die("realloc");
        }

        list->items = new_items;
        list->capacity = new_capacity;
    }

    list->items[list->size] = malloc(strlen(word) + 1);
    if (list->items[list->size] == NULL) {
        die("malloc");
    }

    strcpy(list->items[list->size], word);
    ++list->size;
}

static int compare_strings(const void *a, const void *b)
{
    const char *const *left = a;
    const char *const *right = b;
    return strcmp(*left, *right);
}

static void free_list(StringList *list)
{
    for (size_t i = 0; i < list->size; ++i) {
        free(list->items[i]);
    }
    free(list->items);
}

int main(int argc, char *argv[])
{
    if (argc != 2) {
        fprintf(stderr, "Usage: %s SOURCE_FILE\n", argv[0]);
        return EXIT_FAILURE;
    }

    FILE *fp = fopen(argv[1], "r");
    if (fp == NULL) {
        perror(argv[1]);
        return EXIT_FAILURE;
    }

    StringList list = {0};
    char buffer[1024];
    int c;

    while ((c = fgetc(fp)) != EOF) {
        if (!is_ident_start(c)) {
            continue;
        }

        size_t len = 0;
        do {
            if (len + 1 >= sizeof(buffer)) {
                fprintf(stderr, "Error: identifier is too long\n");
                fclose(fp);
                free_list(&list);
                return EXIT_FAILURE;
            }

            buffer[len++] = (char)c;
            c = fgetc(fp);
        } while (c != EOF && is_ident_char(c));

        buffer[len] = '\0';
        add_identifier(&list, buffer);

        if (c != EOF) {
            ungetc(c, fp);
        }
    }

    fclose(fp);

    qsort(list.items, list.size, sizeof(*list.items), compare_strings);

    for (size_t i = 0; i < list.size; ++i) {
        if (i == 0 || strcmp(list.items[i], list.items[i - 1]) != 0) {
            puts(list.items[i]);
        }
    }

    free_list(&list);
    return EXIT_SUCCESS;
}
