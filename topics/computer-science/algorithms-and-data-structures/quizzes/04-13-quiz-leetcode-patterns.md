---
title: Quiz interaktywny — Wzorce LeetCode (Two Pointers, Binary Search, Grafy, DP)
topic: computer-science
tags:
  - quiz
  - algorithms
  - leetcode
updated: 2026-12-30
---

# Quiz: Wzorce LeetCode i Wybór Algorytmu

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź użytkownika i po ocenie przechodź dalej. Przy pytaniach o dobór wzorca dopytaj też o złożoność czasową i pamięciową.

---

## Bank pytań (8 pytań)

1. **[Rozpoznawanie wzorca]** Zadanie brzmi: *„Znajdź długość najdłuższego ciągłego podnapisu zawierającego co najwyżej `k` różnych znaków”*. Jaki wzorzec wybierzesz i jak zmieniają się wskaźniki?
   * *Kryteria:* Sliding Window o zmiennym rozmiarze `[left..right]` + `HashMap<Char, Int>`; gdy `map.size > k`, przesuwamy `left++` i zmniejszamy/usuwamy z mapy; $O(n)$ czasu, $O(k)$ pamięci.
2. **[Sliding Window pułapka]** Dlaczego w *Longest Substring Without Repeating Characters* z mapą `lastSeen` dla wejścia `"abba"` nie wolno pisać `left = prev + 1` bez `max(left, ...)`?
   * *Kryteria:* na końcu drugiego `'a'` `prev` wskazuje na stary indeks `0`, który jest już za obecnym `left = 2`, więc cofnęlibyśmy okno obejmując duplikat `'bb'`.
3. **[Binary Search]** Dlaczego piszemy `left + (right - left) / 2` oraz kiedy w pętli dajemy `while (left <= right)`?
   * *Kryteria:* ochrona przed *integer overflow*; `<=` dla przedziału domkniętego, gdy 1-elementowy przypadek `left == right` też wymaga sprawdzenia.
4. **[BST pułapka]** Dlaczego sprawdzanie wyłącznie `node.left.val < node.val < node.right.val` NIE wystarcza do walidacji poprawnego BST?
   * *Kryteria:* każdy węzeł w prawym poddrzewie danego przodka musi być od niego większy, a w lewym poddrzewie — mniejszy (dlatego przekazujemy w dół drzewa przedział `(min, max)`).
5. **[BFS vs DFS]** Kiedy w grafie **bez wag** musisz użyć BFS zamiast DFS?
   * *Kryteria:* gdy szukasz **najkrótszej ścieżki** (minimalnej liczby krawędzi/kroków), bo BFS przeszukuje warstwami odległości.
6. **[Topological Sort]** Jak za pomocą algorytmu Kahna (stopnie wejściowe `inDegree`) wykryć cykl w grafie skierowanym (np. *Course Schedule*)?
   * *Kryteria:* startujemy z wierzchołków o `inDegree == 0`; zdejmując z kolejki dekrementujemy sąsiadów; jeśli liczba odwiedzonych < `numCourses`, reszta ma niezerowe `inDegree` i tkwi w cyklu.
7. **[Backtracking]** O czym musisz pamiętać przy dodawaniu aktualnej ścieżki `path` do listy wyników `result`, oraz co robisz po powrocie z rekurencji?
   * *Kryteria:* dodać **kopię** (`path.toList()` / `new ArrayList<>(path)`), a po powrocie z rekurencji cofnąć wybór (`removeLast()`).
8. **[DP vs Greedy]** Wyjaśnij na przykładzie monet `[1, 3, 4]` i kwoty `6`, dlaczego algorytm zachłanny (Greedy) przegrywa z Dynamic Programming.
   * *Kryteria:* Greedy wybiera największą monetę (`4 + 1 + 1 = 3` monety), a optymalne DP znajduje kombinację `3 + 3 = 2` monety, rozważając podproblemy `dp[x - coin]`.
