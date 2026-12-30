---
title: Stos (Stack), Kolejka (Queue / Deque) i Monotonic Stack
topic: computer-science
tags:
  - data-structures
  - stack
  - queue
  - monotonic-stack
updated: 2026-12-30
---

# Stos (`Stack`), Kolejka (`Queue`) i Monotonic Stack

---

## 1. Podstawy i wybór klasy w Javie/Kotlinie

* **Stos (LIFO — Last In, First Out):** dostęp tylko do wierzchołka (`push`, `pop`, `peek` w **$O(1)$**). Używany przy zagnieżdżeniach (nawiasy, tagi HTML), cofaniu, iteracyjnym DFS.
* **Kolejka (FIFO — First In, First Out):** dodajesz na koniec, wyjmujesz z początku (`offer`, `poll`, `peek` w **$O(1)$**). Podstawa **BFS** (przeszukiwanie wszerz).
* **Złota zasada JDK:** nie używaj przestarzałego `java.util.Stack` (dziedziczy po synchronizowanym `Vector`). Zawsze używaj **`ArrayDeque`** (zarówno w Javie, jak i w Kotlinie).

---

## 2. Zadanie krok po kroku #1: *Valid Parentheses* (Easy)

**Problem:** Czy ciąg nawiasów `()[]{}` jest poprawnie domknięty?

```java
public boolean isValid(String s) {
    Deque<Character> stack = new ArrayDeque<>();
    for (char c : s.toCharArray()) {
        if (c == '(') stack.push(')');
        else if (c == '[') stack.push(']');
        else if (c == '{') stack.push('}');
        else if (stack.isEmpty() || stack.pop() != c) return false;
    }
    return stack.isEmpty(); // chroni przed niezamkniętym "("
}
```
* **Czas:** $O(n)$ | **Pamięć:** $O(n)$

---

## 3. Monotonic Stack — zadanie krok po kroku #2: *Daily Temperatures* (Medium)

**Problem:** Mając tablicę temperatur `T = [73, 74, 75, 71, 69, 72, 76, 73]`, dla każdego dnia podaj, **ile dni trzeba czekać na wyższą temperaturę** (albo `0`, jeśli nigdy nie będzie cieplej).

### Tok myślenia:
1. Brute force szuka dla każdego dnia w prawo → $O(n^2)$.
2. **Idea Monotonic Decreasing Stack:** na stosie trzymamy **indeksy dni**, które *wciąż czekają* na cieplejszy dzień (ich temperatury są ułożone malejąco od dołu do góry stosu).
3. Gdy przychodzi dzień `i` o temperaturze `T[i]`: dopóki na szczycie stosu jest dzień `prevIdx`, który był **chłodniejszy** (`T[i] > T[prevIdx]`), to dla `prevIdx` właśnie znaleźliśmy pierwszy cieplejszy dzień! Zdejmujemy go ze stosu i wpisujemy `ans[prevIdx] = i - prevIdx`.
4. Każdy indeks wchodzi na stos **raz** i schodzi **raz** → łączny czas to **$O(n)$**!

```kotlin
fun dailyTemperatures(temperatures: IntArray): IntArray {
    val ans = IntArray(temperatures.size)
    val stack = ArrayDeque<Int>() // trzyma indeksy malejących temperatur
    for (i in temperatures.indices) {
        while (stack.isNotEmpty() && temperatures[i] > temperatures[stack.last()]) {
            val prevIdx = stack.removeLast()
            ans[prevIdx] = i - prevIdx
        }
        stack.addLast(i)
    }
    return ans
}
```
* **Czas:** $O(n)$ | **Pamięć:** $O(n)$
