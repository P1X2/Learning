---
title: Backtracking i Drzewo Prefiksowe (Trie)
topic: computer-science
tags:
  - algorithms
  - backtracking
  - trie
updated: 2026-12-30
---

# Backtracking i Drzewo Prefiksowe (`Trie`)

---

## 1. Backtracking (przeszukiwanie z nawrotami)

Gdy zadanie każe Ci wygenerować **wszystkie** podzbiory, kombinacje, permutacje albo znaleźć ścieżkę w łamigłówce (np. Sudoku, Word Search), a limit `n` jest mały ($n \le 20$), używasz **Backtrackingu**.

### Uniwersalny szablon 3 kroków:
1. **Warunek stopu:** czy doszliśmy do poprawnego pełnego rozwiązania? → skopiuj `ArrayList(path)` do wyniku i `return`.
2. **Wybierz (Choose):** dodaj kolejny kandydat do `path`.
3. **Eksploruj i Cofnij (Explore & Unchoose):** wywołaj rekurencję, a po powrocie **usuń ostatni element** (`path.removeLast()`), żeby wypróbować inną gałąź!

### Zadanie krok po kroku: *Subsets* (Medium)
Dla `nums = [1, 2, 3]` zwróć wszystkie $2^3 = 8$ podzbiorów (`[]`, `[1]`, `[1,2]`, ...).

```kotlin
fun subsets(nums: IntArray): List<List<Int>> {
    val result = mutableListOf<List<Int>>()
    val path = mutableListOf<Int>()

    fun dfs(idx: Int) {
        if (idx == nums.size) {
            result.add(path.toList()) // kopia listy!
            return
        }
        // Gałąź 1: bierzemy nums[idx]
        path.add(nums[idx])
        dfs(idx + 1)
        path.removeAt(path.lastIndex) // cofnięcie (backtrack)

        // Gałąź 2: pomijamy nums[idx]
        dfs(idx + 1)
    }

    dfs(0)
    return result
}
```
* **Czas:** $O(n \cdot 2^n)$ | **Pamięć:** $O(n)$ (głębokość rekurencji)

---

## 2. Trie (Drzewo Prefiksowe)

* **Po co istnieje:** gdy masz tysiące słów i chcesz błyskawicznie sprawdzać **`startsWith("app")`** (autouzupełnianie) albo wyszukiwać słowa z wieloznacznikami.
* Każdy węzeł `TrieNode` ma tablicę/mapę dzieci (dla `a-z`: `TrieNode[26]`) i flagę `isEndOfWord`.
* Wstawienie i wyszukanie słowa/prefiksu długości $L$ kosztuje **$O(L)$** — niezależnie od tego, czy w słowniku jest 100 czy 10 milionów słów!
