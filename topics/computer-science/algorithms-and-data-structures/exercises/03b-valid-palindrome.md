# Zadanie 03b: Valid Palindrome

**Poziom:** Poziom 1 (Easy) | **Wzorzec:** Two Pointers | **Język:** Java lub Kotlin

---

## Treść
Sprawdź, czy napis `s` jest palindromem po zamianie dużych liter na małe i zignorowaniu wszystkich znaków niealfanumerycznych (`Character.isLetterOrDigit`).

### Przykłady
* `"A man, a plan, a canal: Panama"` → `true`
* `"race a car"` → `false`
* `" "` → `true`

## Wymagania
1. Nie twórz nowego oczyszczonego napisu (żeby nie zużywać $O(n)$ pamięci) — użyj **Two Pointers** `left` i `right` na oryginalnym napisie, przeskakując znaki niealfanumeryczne.
2. Złożoność docelowa: Czas $O(n)$, Pamięć $O(1)$.
