---
title: Wzorzec Two Pointers (Dwa Wskaźniki)
topic: computer-science
tags:
  - algorithms
  - two-pointers
  - leetcode
updated: 2026-12-30
---

# Wzorzec Two Pointers (Dwa Wskaźniki)

**Two Pointers** pozwala przejść tablicę lub napis używając dwóch indeksów (`left` i `right`), dzięki czemu często schodzisz z czasu $O(n^2)$ do **$O(n)$** przy zachowaniu **$O(1)$ dodatkowej pamięci**.

---

## 1. Kiedy działa Two Pointers?

* Gdy sprawdzasz **symetrię** od dwóch końców (`left = 0`, `right = n - 1` idą ku sobie — np. *Valid Palindrome*).
* Gdy tablica jest **posortowana** (lub możesz ją posortować za $O(n \log n)$!) i szukasz pary/trójki o zadanej sumie.
* Gdy modyfikujesz tablicę **w miejscu** (jeden wskaźnik czyta `read`, drugi zapisuje `write` — np. usuwanie duplikatów z posortowanej tablicy).

---

## 2. Zadanie krok po kroku #1: *Container With Most Water* (Medium)

**Problem:** Tablica `height` reprezentuje wysokość pionowych słupków. Wybierz dwa słupki, które wraz z osią X pomieszczą najwięcej wody (`min(h[l], h[r]) * (r - l)`).

### Tok myślenia:
1. Zaczynamy maksymalnie szeroko: `left = 0`, `right = n - 1`.
2. Wysokość wody ogranicza **niższy** z dwóch słupków.
3. Gdy przesuwamy wskaźnik do środka, szerokość `(right - left)` zawsze maleje. Więc jedyną szansą na większe pole jest znalezienie **wyższego słupka**!
4. Jeśli przesuniesz *wyższy* słupek, wysokość wody nadal będzie ograniczona przez ten niższy (lub jeszcze niższy), a szerokość zmaleje — nigdy nie poprawisz wyniku. Dlatego **zawsze przesuwamy niższy słupek**!

```kotlin
fun maxArea(height: IntArray): Int {
    var left = 0
    var right = height.lastIndex
    var best = 0
    while (left < right) {
        val h = minOf(height[left], height[right])
        best = maxOf(best, h * (right - left))
        if (height[left] < height[right]) left++ else right--
    }
    return best
}
```
* **Czas:** $O(n)$ | **Pamięć:** $O(1)$

---

## 3. Zadanie krok po kroku #2: *3Sum* (Medium)

**Problem:** Znajdź wszystkie unikalne trójki `[a, b, c]` w tablicy `nums`, takie że `a + b + c == 0`.

### Tok myślenia:
1. **Sortujemy tablicę** ($O(n \log n)$). Dzięki temu łatwo pomijamy duplikaty i możemy użyć Two Pointers!
2. Pętla `for (i in 0 until n - 2)` blokuje pierwszy element `nums[i]`.
3. Jeśli `i > 0 && nums[i] == nums[i - 1]` → **pomiń**, bo wygenerujesz duplikaty trójek!
4. Dla reszty tablicy (`left = i + 1`, `right = n - 1`) szukamy dwóch liczb sumujących się do `-nums[i]` (identycznie jak Two Sum II). Po znalezieniu trójki przesuwamy `left++` i pomijamy powtarzające się wartości `nums[left]`.

```java
public List<List<Integer>> threeSum(int[] nums) {
    Arrays.sort(nums);
    List<List<Integer>> res = new ArrayList<>();
    for (int i = 0; i < nums.length - 2; i++) {
        if (nums[i] > 0) break; // posortowane — dalej same dodatnie nie dadzą 0
        if (i > 0 && nums[i] == nums[i - 1]) continue;

        int left = i + 1, right = nums.length - 1;
        while (left < right) {
            int sum = nums[i] + nums[left] + nums[right];
            if (sum < 0) left++;
            else if (sum > 0) right--;
            else {
                res.add(List.of(nums[i], nums[left], nums[right]));
                left++;
                right--;
                while (left < right && nums[left] == nums[left - 1]) left++;
            }
        }
    }
    return res;
}
```
* **Czas:** $O(n^2)$ | **Pamięć:** $O(1)$ dodatkowej (pomijając listę wynikową i pamięć sortowania)
