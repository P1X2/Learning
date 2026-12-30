# Zadanie 02b: Two Sum

**Poziom:** Poziom 1 (Easy) | **Wzorzec:** Arrays & Hashing | **Język:** Java lub Kotlin

---

## Treść
Mając tablicę `nums` i liczbę `target`, zwróć indeksy dwóch różnych elementów sumujących się do `target`.

### Przykłady
* `nums = [2, 7, 11, 15], target = 9` → `[0, 1]`
* `nums = [3, 3], target = 6` → `[0, 1]` (uwaga na duplikaty tej samej liczby!)

## Wymagania
1. Zaimplementuj z pamięci w **jednym przejściu** z `HashMap` ($O(n)$ czasu, $O(n)$ pamięci) bez zaglądania do [`02-arrays-and-hashing.md`](../notes/02-arrays-and-hashing.md).
2. Przetestuj przypadek `[3, 2, 4], target = 6` (upewnij się, że nie użyjesz tego samego indeksu `0` dwa razy dla `3 + 3`!).
