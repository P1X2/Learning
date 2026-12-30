---
title: Przedziały (Intervals) i algorytmy zachłanne (Greedy)
topic: computer-science
tags:
  - algorithms
  - intervals
  - greedy
updated: 2026-12-30
---

# Przedziały (`Intervals`) i algorytmy zachłanne (`Greedy`)

---

## 1. Złota zasada zadań przedziałowych

Prawie każde zadanie na przedziałach `[start, end]` (np. rezerwacje sal konferencyjnych, scalanie przedziałów, usuwanie nakładających się spotkań) zaczyna się od jednego kroku: **posortuj przedziały po `start` (lub po `end`)!**

* Dwa przedziały `A` i `B` (gdzie `A.start <= B.start`) **nachodzą na siebie** wtedy i tylko wtedy, gdy `B.start <= A.end`.

---

## 2. Zadanie krok po kroku: *Merge Intervals* (Medium)

**Problem:** Scal nachodzące przedziały: `[[1,3], [2,6], [8,10], [15,18]]` → `[[1,6], [8,10], [15,18]]`.

### Tok myślenia:
1. Sortujemy po `interval[0]` rosnąco ($O(n \log n)$).
2. Wrzucamy pierwszy przedział do `merged`.
3. Dla kolejnego przedziału `curr`: jeśli `curr[0] <= last[1]`, rozszerzamy `last[1] = max(last[1], curr[1])` (uwaga: przypadek `[1, 10]` i `[2, 5]` — dlatego `max` jest konieczny!). W przeciwnym razie dodajemy `curr` jako nowy element.

```kotlin
fun merge(intervals: Array<IntArray>): Array<IntArray> {
    intervals.sortBy { it[0] }
    val merged = mutableListOf<IntArray>()
    for (curr in intervals) {
        if (merged.isEmpty() || merged.last()[1] < curr[0]) {
            merged.add(curr)
        } else {
            merged.last()[1] = maxOf(merged.last()[1], curr[1])
        }
    }
    return merged.toTypedArray()
}
```
* **Czas:** $O(n \log n)$ | **Pamięć:** $O(n)$

---

## 3. Algorytmy zachłanne (*Greedy*)

Algorytm zachłanny podejmuje w każdym kroku **lokalnie najlepszą decyzję** bez cofania się. Przykład: *Jump Game* (trzymasz najdalszy indeks `maxReach`, do którego możesz doskoczyć w jednym przejściu $O(n)$) albo *Best Time to Buy and Sell Stock* (śledzisz najniższą dotychczasową cenę zakupu).
