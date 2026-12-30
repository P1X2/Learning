# Zadanie 12: Coin Change (1D Dynamic Programming)

**Poziom:** Poziom 2 (Medium) | **Wzorzec:** 1D DP | **Język:** Java lub Kotlin

---

## Treść
Mając tablicę nominałów `coins` i kwotę `amount`, zwróć minimalną liczbę monet potrzebną do uzyskania `amount` (albo `-1`, jeśli się nie da).

## Wymagania
1. Zaimplementuj iteracyjną wersję **Bottom-Up** z tablicą `dp[0..amount]`.
2. Przetestuj kluczowy przypadek pokazujący wyższość DP nad Greedy: `coins = [1, 3, 4], amount = 6` → wynik musi wynosić `2` (`3 + 3`), a nie `3` (`4 + 1 + 1`), oraz `amount = 0` (`0`) i brak rozwiązania (`coins = [2], amount = 3` → `-1`).
