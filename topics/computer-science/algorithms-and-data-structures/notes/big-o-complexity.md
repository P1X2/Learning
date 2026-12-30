---
title: Złożoność Big-O, pamięć RAM i model myślowy LeetCode
topic: computer-science
tags:
  - algorithms
  - big-o
  - complexity
updated: 2026-12-30
---

# Złożoność Big-O i Model Myślowy

Jeśli nie masz wcześniejszego doświadczenia z algorytmami, to jest **najważniejsza lekcja na start**: nie piszemy kodu tylko po to, by zadziałał dla 5 liczb. Musimy wiedzieć, jak szybko rośnie czas pracy i zużycie pamięci, gdy wejście $n$ urośnie do $100\,000$ elementów.

---

## 1. Co oznacza Big-O?

**Big-O** opisuje górną granicę tempa wzrostu liczby operacji (złożoność czasowa) lub zajmowanej pamięci (złożoność pamięciowa) w najgorszym przypadku, gdy $n \to \infty$. Pomijamy stałe mnożniki ($O(3n) = O(n)$) i słabsze wyrazy ($O(n^2 + 5n + 10) = O(n^2)$).

| Złożoność | Intuicja | Przykład w kodzie |
| :--- | :--- | :--- |
| $O(1)$ | Stały czas — niezależny od rozmiaru $n$ | `arr[5]`, `hashMap.get(key)` |
| $O(\log n)$ | W każdym kroku odrzucasz **połowę** danych | Binary Search |
| $O(n)$ | Przeglądasz każdy element raz (lub stałą liczbę razy) | Jedna pętla `for`, HashMap zliczający |
| $O(n \log n)$ | Dzielisz dane na połówki i każdą warstwę przechodzisz liniowo | `Arrays.sort(Object[])` / `Collections.sort` (TimSort), MergeSort, budowanie i opróżnianie Heapa *(uwaga: `Arrays.sort(int[])` używa Dual-Pivot Quicksort — średnio $O(n \log n)$, pesymistycznie $O(n^2)$)* |
| $O(n^2)$ | Dla każdego z $n$ elementów przeglądasz wszystkie $n$ elementów | Dwie zagnieżdżone pętle `for` (każda para) |
| $O(2^n)$ / $O(n \cdot 2^n)$ | W każdym kroku rozgałęziasz się na 2 decyzje (wziąć / nie wziąć) | Zliczanie podzbiorów ($O(2^n)$) / generowanie i kopiowanie wszystkich podzbiorów ($O(n \cdot 2^n)$) |
| $O(n!)$ / $O(n \cdot n!)$ | Wszystkie możliwe kolejności | Zliczanie permutacji ($O(n!)$) / generowanie i kopiowanie wszystkich permutacji ($O(n \cdot n!)$) |

> [!TIP]
> **Pamięć (Space Complexity):** liczymy dodatkowe struktury (nowe tablice, mapy, zbiory), a **także głębokość stosu wywołań rekurencji (Call Stack)**! Rekurencja schodząca na głębokość $n$ zużywa $O(n)$ pamięci.

---

## 2. Złoty trik: jak z limitu `n` w zadaniu odgadnąć złożoność?

Współczesne środowisko wykonawcze (LeetCode) bezpiecznie wykonuje ~$10^7$ – $10^8$ prostych operacji w ~1 sekundę. Spójrz na `Constraints` na dole treści zadania:

| Limit `n` w treści | Akceptowalna złożoność | Podpowiedź, czego szukać |
| :--- | :--- | :--- |
| $n \le 10$ – $12$ | $O(n!)$ | Permutacje / Backtracking |
| $n \le 20$ | $O(2^n)$ lub $O(n \cdot 2^n)$ | Podzbiory / Backtracking |
| $n \le 1\,000$ – $5\,000$ | $O(n^2)$ | Dwie pętle, proste 2D DP |
| $n \le 10^5$ – $10^6$ | **$O(n \log n)$ lub $O(n)$** | **HashMap, Two Pointers, Sliding Window, Sortowanie, Heap, Binary Search** |
| $n \ge 10^8$ – $10^9$ | $O(\log n)$ lub $O(1)$ | Binary Search albo wzór matematyczny |

---

## 3. Schemat 6 kroków na rozmowie Live Coding

Nigdy nie rzucaj się od razu na kodowanie. Powiedz na głos:
1. **Doprecyzuj dane wejściowe:** Czy posortowane? Czy są liczby ujemne / duplikaty? Czy tablica może być pusta?
2. **Przejdź mały przykład ręcznie** (normalny + brzegowy).
3. **Nazwij Brute Force:** *„Naiwne rozwiązanie to dwie pętle w $O(n^2)$ czasu i $O(1)$ pamięci. Spróbujmy zejść do $O(n)$.”*
4. **Dobierz wzorzec** (np. *szukam pary/duplikatu → HashMap/HashSet*).
5. **Napisz czytelny kod.**
6. **Prześledź kod na głos (*dry-run*) i podaj czas/pamięć Big-O.**
