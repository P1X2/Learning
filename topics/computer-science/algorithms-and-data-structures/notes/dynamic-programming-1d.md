---
title: Programowanie dynamiczne 1D (Dynamic Programming od zera)
topic: computer-science
tags:
  - algorithms
  - dynamic-programming
  - leetcode
updated: 2026-12-30
---

# Programowanie Dynamiczne 1D (DP od zera)

Programowanie dynamiczne brzmi strasznie, ale w istocie to bardzo prosta idea: **rozbijasz duży problem na mniejsze podproblemy i zapisujesz ich wyniki, żeby nie liczyć tego samego tysiąc razy**.

---

## 1. Kiedy stosujemy DP, a nie Greedy?

Gdy w każdym kroku masz wybór (np. wziąć monetę lub nie, okraść dom lub pominąć), a lokalnie najlepszy wybór **nie gwarantuje** najlepszego wyniku globalnego! (Np. monety `[1, 3, 4]` i kwota `6`: zachłanne podejście bierze `4 + 1 + 1 = 3 monety`, a optymalne DP bierze `3 + 3 = 2 monety`!).

### Dwa sposoby zapisu:
1. **Top-Down (Rekurencja + Memoization):** piszesz naturalną rekurencję i dodajesz tablicę/mapę `memo`, w której zapamiętujesz obliczony wynik dla parametru `i`.
2. **Bottom-Up (Tabulation):** iteracyjnie wypełniasz tablicę `dp[]` od najmniejszych wartości (`dp[0]`, `dp[1]`) aż do `dp[n]`.

---

## 2. Zadanie krok po kroku #1: *Climbing Stairs* (Easy)

Możesz wejść po 1 lub po 2 stopnie. Na ile sposobów wejdziesz na stopień `n`?
* Żeby stanąć na stopniu `i`, musiałeś przyjść ze stopnia `i - 1` albo `i - 2`.
* Wzór przejścia: `dp[i] = dp[i - 1] + dp[i - 2]` (ciąg Fibonacciego!).

---

## 3. Zadanie krok po kroku #2: *Coin Change* (Medium — klasyk!)

**Problem:** Mając nominały `coins` (nieskończona liczba sztuk każdego nominału) i kwotę `amount`, zwróć **minimalną liczbę monet** potrzebną do jej wydania (lub `-1`, jeśli się nie da).

### Tok myślenia (Bottom-Up):
1. Definiujemy znaczenie tablicy: **`dp[x]` = minimalna liczba monet potrzebna do złożenia kwoty `x`**.
2. Stan początkowy: `dp[0] = 0` (na kwotę 0 potrzeba 0 monet). Resztę wypełniamy wartością „nieskończoność” (`amount + 1`).
3. Dla każdej kwoty `x` od `1` do `amount`: sprawdzamy każdą monetę `c`. Jeśli `x - c >= 0`, to mamy kandydata: `dp[x] = min(dp[x], 1 + dp[x - c])`.
4. Na końcu: jeśli `dp[amount] > amount`, zwracamy `-1`, w przeciwnym razie `dp[amount]`.

```kotlin
fun coinChange(coins: IntArray, amount: Int): Int {
    val inf = amount + 1
    val dp = IntArray(amount + 1) { inf }
    dp[0] = 0

    for (x in 1..amount) {
        for (coin in coins) {
            if (x - coin >= 0) {
                dp[x] = minOf(dp[x], 1 + dp[x - coin])
            }
        }
    }
    return if (dp[amount] > amount) -1 else dp[amount]
}
```
* **Czas:** $O(\text{amount} \cdot \text{coins.size})$ | **Pamięć:** $O(\text{amount})$
