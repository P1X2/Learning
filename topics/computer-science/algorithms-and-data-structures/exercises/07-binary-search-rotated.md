# Zadanie 07: Binary Search w posortowanej i obróconej tablicy

**Poziom:** Poziom 1/2 | **Wzorzec:** Binary Search | **Język:** Java lub Kotlin

---

## Treść (2 części)
1. Napisz klasyczny `binarySearch(nums, target)` w $O(\log n)$ oraz wariant `findFirst(nums, target)` dla tablicy z duplikatami (np. `[1, 2, 2, 2, 5]`, `target = 2` → indeks `1`).
2. Napisz `searchRotated(nums, target)` dla obróconej tablicy bez duplikatów (np. `[4, 5, 6, 7, 0, 1, 2]`).

## Wymagania
* Użyj `left + (right - left) / 2`.
* Przetestuj przypadek 1-elementowy, brak elementu (`-1`), oraz target na pierwszym i ostatnim indeksie.
