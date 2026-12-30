---
title: Wyszukiwanie binarne (Binary Search) i warianty
topic: computer-science
tags:
  - algorithms
  - binary-search
  - leetcode
updated: 2026-12-30
---

# Wyszukiwanie binarne (`Binary Search`)

Gdy widzisz słowo **posortowana (sorted)** lub wymóg złożoności **$O(\log n)$**, pierwsza myśl to **Binary Search**. W każdym kroku odrzucasz połowę pozostałego przedziału poszukiwań.

---

## 1. Szablon klasyczny i 3 pułapki brzegowe

1. **Warunek pętli:** `while (left <= right)` (dla przedziału domkniętego `[left, right]`, bo przypadek `left == right` ma 1 element, który też trzeba sprawdzić!).
2. **Overflow przy środku:** zawsze `val mid = left + (right - left) / 2` (nigdy `(left + right) / 2`).
3. **Nieskończona pętla:** zawsze zmniejszaj przedział przez `left = mid + 1` i `right = mid - 1` (nigdy `left = mid` przy `left <= right`!).

### Szukanie skrajnie lewego / prawego wystąpienia (np. *First Bad Version*):
Jeśli element w `mid` spełnia warunek, **nie przerywasz od razu**, tylko zapamiętujesz `ans = mid` i szukasz dalej w lewo (`right = mid - 1`), sprawdzając, czy istnieje wcześniejszy!

---

## 2. Zadanie krok po kroku: *Search in Rotated Sorted Array* (Medium)

**Problem:** Posortowana rosnąco tablica bez duplikatów została obrócona (np. `[4, 5, 6, 7, 0, 1, 2]`). Znajdź `target` w $O(\log n)$.

### Tok myślenia:
1. Po wybraniu `mid` jedna z dwóch połówek (`[left..mid]` lub `[mid..right]`) jest **zawsze posortowana**.
2. Sprawdzamy `if (nums[left] <= nums[mid])` → lewa połowa jest posortowana:
   * Jeśli `target` leży pomiędzy `nums[left]` a `nums[mid]`, to na pewno jest w lewej → `right = mid - 1`.
   * W przeciwnym razie idziemy w prawo → `left = mid + 1`.
3. Jeśli lewa nie była posortowana → to prawa `[mid..right]` jest posortowana i robimy lustrzany test.

```java
public int search(int[] nums, int target) {
    int left = 0, right = nums.length - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (nums[mid] == target) return mid;

        if (nums[left] <= nums[mid]) {
            if (target >= nums[left] && target < nums[mid]) right = mid - 1;
            else left = mid + 1;
        } else {
            if (target > nums[mid] && target <= nums[right]) left = mid + 1;
            else right = mid - 1;
        }
    }
    return -1;
}
```
* **Czas:** $O(\log n)$ | **Pamięć:** $O(1)$
