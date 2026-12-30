# Zadanie 05: Longest Substring Without Repeating Characters

**Poziom:** Poziom 2 (Medium) | **Wzorzec:** Sliding Window | **Język:** Java lub Kotlin

---

## Treść
Znajdź długość najdłuższego ciągłego podnapisu (`substring`) bez powtarzających się znaków.

### Przykłady
* `"abcabcbb"` → `3` (`"abc"`)
* `"bbbbb"` → `1`
* `"pwwkew"` → `3` (`"wke"`)
* `"abba"` → `2` (test pułapki cofania wskaźnika `left`!)

## Wymagania
1. Zaimplementuj samodzielnie wzorzec **Sliding Window** w czasie $O(n)$.
2. Koniecznie dodaj test jednostkowy dla `"abba"` oraz pustego napisu `""`.
