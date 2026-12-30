---
title: Wzorzec Sliding Window (Okno Przesuwne)
topic: computer-science
tags:
  - algorithms
  - sliding-window
  - leetcode
updated: 2026-12-30
---

# Wzorzec Sliding Window (Okno Przesuwne)

**Sliding Window** służy do zadań, w których szukasz **najdłuższego, najkrótszego lub optymalnego ciągłego fragmentu** tablicy lub napisu (*subarray / substring*).

---

## 1. Dwa warianty Sliding Window

1. **Okno o stałym rozmiarze `k`:** np. *„maksymalna suma `k` kolejnych elementów”*. Przesuwasz oba końce naraz (`dodaj nums[right]`, `odejmij nums[right - k]`).
2. **Okno o zmiennym rozmiarze `[left..right]` (najczęstsze na rozmowach!):**
   * `right` przesuwa się zawsze w prawo (rozszerza okno, wciąga nowy element do stanu okna).
   * Gdy okno **łamie warunek** (np. pojawił się duplikat lub za dużo różnych znaków), przesuwamy `left++` w pętli `while` dotąd, aż okno znów będzie poprawne.
   * Ponieważ zarówno `left`, jak i `right` idą wyłącznie do przodu (max $n$ razy), łączny czas to **$O(n)$**!

---

## 2. Zadanie krok po kroku: *Longest Substring Without Repeating Characters* (Medium)

**Problem:** Dla napisu `s` znajdź długość najdłuższego ciągłego podnapisu bez powtórzonych znaków (`"abcabcbb"` → `3`, `"abba"` → `2`).

### Tok myślenia i pułapka `"abba"`:
1. Trzymamy `lastSeen: Map<Char, Int>` — pod jakim indeksem ostatnio widzieliśmy dany znak.
2. Gdy na pozycji `right` pojawia się znak `ch`, który był już widziany na pozycji `prev`:
   * Jeśli `prev` jest **wewnątrz** obecnego okna (`prev >= left`), musimy skoczyć początkiem okna na `prev + 1`.
   * **Pułapka `"abba"`:** na `right = 3` (`'a'`) mapa pamięta `'a'` z indeksu `0`, ale `left` jest już na indeksie `2` (przez `'bb'`)! Dlatego **nigdy nie cofamy `left` w lewo** — piszemy `left = maxOf(left, prev + 1)`.

```kotlin
fun lengthOfLongestSubstring(s: String): Int {
    val lastSeen = HashMap<Char, Int>()
    var left = 0
    var maxLen = 0
    for (right in s.indices) {
        val ch = s[right]
        lastSeen[ch]?.let { prev ->
            left = maxOf(left, prev + 1)
        }
        lastSeen[ch] = right
        maxLen = maxOf(maxLen, right - left + 1)
    }
    return maxLen
}
```
* **Czas:** $O(n)$ | **Pamięć:** $O(\min(n, |\Sigma|))$ (rozmiar alfabetu)
