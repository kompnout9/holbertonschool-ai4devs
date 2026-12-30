#include <stdio.h>

/**
 * Checks whether a given year is a leap year.
 * Returns 1 if leap year, 0 otherwise.
 */
int is_leap_year(int year) {
    if ((year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)) {
        return 1;
    }
    return 0;
}

int main(void) {
    int years[] = {1900, 2000, 2024, 2025};
    int count = sizeof(years) / sizeof(years[0]);

    for (int i = 0; i < count; i++) {
        printf("%d: %s\n", years[i], is_leap_year(years[i]) ? "Leap" : "Not leap");
    }
    return 0;
}
