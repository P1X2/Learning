# Zadanie 05: Valid Parentheses & Min Stack

**Poziom:** Poziom 1/2 | **Wzorzec:** Stack | **Język:** Java lub Kotlin

---

## Treść (2 części)
1. **Valid Parentheses:** sprawdź poprawność domknięcia nawiasów `()[]{}` za pomocą `ArrayDeque`.
2. **Min Stack:** zaprojektuj klasę `MinStack` wspierającą `push(val)`, `pop()`, `top()` oraz **`getMin()`** — **każda operacja musi działać w czasie $O(1)$!**

## Wskazówka do Min Stack
Zamiast jednego stosu przechowuj pary `(wartość, dotychczasoweMinimum)` albo utrzymuj drugi pomocniczy stos minimów. Przetestuj przypadek z wielokrotnym powtórzeniem tej samej najmniejszej liczby (np. push `2, 0, 3, 0`, potem `pop()`, potem `getMin()`).
