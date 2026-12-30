# Zadanie 03a: Odwrócenie tablicy w miejscu

**Poziom:** Poziom 0 (Rozgrzewka) | **Wzorzec:** Two Pointers | **Język:** Java lub Kotlin

---

## Treść
Napisz funkcję `reverseInPlace(chars: CharArray)`, która odwraca zawartość tablicy znaków **bez alokowania nowej tablicy** (pamięć $O(1)$).

### Przykłady
* `['h','e','l','l','o']` → `['o','l','l','e','h']`
* `['a']` → `['a']`
* `[]` → `[]`

## Wymagania i testy do napisania
1. Zastosuj dwa wskaźniki `left = 0` i `right = chars.size - 1`.
2. Przetestuj: tablicę parzystą, nieparzystą, 1-elementową i pustą.
3. Po rozwiązaniu podaj na głos złożoność czasową i pamięciową.
