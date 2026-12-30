---
title: Kopiec (Heap) i Kolejka Priorytetowa (PriorityQueue)
topic: computer-science
tags:
  - data-structures
  - heap
  - priority-queue
updated: 2026-12-30
---

# Kopiec (`Heap`) i Kolejka Priorytetowa (`PriorityQueue`)

Gdy potrzebujesz ciągle mieć szybki dostęp do **najmniejszego** lub **największego** elementu w zbiorze, do którego cały czas dochodzą nowe dane (albo szukasz **K największych/najmniejszych** elementów), sięgasz po **Heap**.

---

## 1. Jak działa pod spodem i złożoności

* **Kompletne drzewo binarne** przechowywane w zwykłej tablicy (dzieci węzła `i` leżą pod indeksami `2*i + 1` oraz `2*i + 2`).
* **Min-Heap** (domyślny w `PriorityQueue` w Javie/Kotlinie): każdy rodzic `<=` swoich dzieci → na szczycie (`peek()`) zawsze minimum.
* **Max-Heap:** każdy rodzic `>=` swoich dzieci (`Comparator.reverseOrder()`).
* **Złożoności:**
  * `peek()`: **$O(1)$**
  * `offer()` / `poll()`: **$O(\log n)$** (przesiewanie w górę lub w dół o wysokość drzewa)
  * Zbudowanie kopca z gotowej tablicy $n$ elementów (*heapify*): **$O(n)$**

---

## 2. Zadanie krok po kroku: *Top K Frequent Elements* (Medium)

**Problem:** Mając tablicę `nums` i liczbę `k`, zwróć `k` najczęściej występujących elementów.

### Tok myślenia:
1. Zliczamy częstości w `HashMap<Int, Int>` (`liczba -> ile razy`) — czas $O(n)$.
2. Chcemy `k` największych częstości. Tworzymy **Min-Heap o rozmiarze max `k`** (porównujący po częstości).
3. Dla każdego wpisu w mapie wrzucamy go do kopca; gdy `heap.size > k`, wywołujemy `heap.poll()`, wyrzucając **najrzadszy** element!
4. Po przejściu mapy w kopcu zostaje dokładnie `k` najczęstszych elementów! *(Alternatywa: Bucket Sort po tablicy częstości daje nawet $O(n)$).*

```kotlin
fun topKFrequent(nums: IntArray, k: Int): IntArray {
    val freq = HashMap<Int, Int>()
    for (n in nums) freq[n] = (freq[n] ?: 0) + 1

    val minHeap = PriorityQueue<Int>(compareBy { freq[it]!! })
    for (num in freq.keys) {
        minHeap.offer(num)
        if (minHeap.size > k) minHeap.poll()
    }
    return IntArray(k) { minHeap.poll() }
}
```
* **Czas:** $O(n \log k)$ | **Pamięć:** $O(n)$
