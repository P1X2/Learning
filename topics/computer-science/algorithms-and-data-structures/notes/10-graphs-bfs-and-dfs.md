---
title: Grafy — reprezentacja, BFS, DFS i Topological Sort
topic: computer-science
tags:
  - algorithms
  - graphs
  - bfs
  - dfs
  - topological-sort
updated: 2026-12-30
---

# Grafy: BFS, DFS i Topological Sort

Graf to zestaw wierzchołków ($V$) i krawędzi ($E$). Na rozmowach spotkasz dwa główne formaty: **siatkę 2D** (wyspy, labirynty) oraz **listę krawędzi** (zależności kursów/zadań, połączenia sieciowe).

---

## 1. Reprezentacja grafu i złota zasada `visited`

* **Lista sąsiedztwa (`Map<Int, List<Int>>` lub `List<List<Int>>`):** standard — zużywa $O(V + E)$ pamięci.
* **Zawsze pilnuj `visited` (`boolean[]` lub `HashSet`):** bez oznaczania odwiedzonych wierzchołków zapętlisz się na pierwszym cyklu.
* **Kiedy BFS, a kiedy DFS?**
  * **BFS (kolejka `ArrayDeque`):** gdy szukasz **najkrótszej ścieżki** w grafie bez wag (minimalna liczba kroków).
  * **DFS (rekurencja/stos):** gdy sprawdzasz spójność, liczysz wyspy, szukasz jakiejkolwiek ścieżki albo wykrywasz cykle.

---

## 2. Zadanie krok po kroku #1: *Number of Islands* (Medium)

**Problem:** W macierzy 2D złożonej z `'1'` (ląd) i `'0'` (woda) policz liczbę osobnych wysp.
1. Idziemy podwójną pętlą po całej siatce.
2. Gdy znajdziemy `'1'`: robimy `islands++` i odpalamy DFS/BFS, który zamienia całą połączoną wyspę na `'0'` (żeby nie policzyć jej drugi raz).
* **Czas:** $O(R \cdot C)$ | **Pamięć:** $O(R \cdot C)$

---

## 3. Zadanie krok po kroku #2: *Course Schedule — Topological Sort* (Medium)

**Problem:** Masz `numCourses` kursów i pary `[a, b]` oznaczające: *„aby wziąć kurs `a`, musisz najpierw ukończyć `b`”* (`b -> a`). Czy da się ukończyć wszystkie kursy? (Czyli: **czy graf skierowany NIE ma cyklu?**)

### Algorytm Kahna (BFS po stopniach wejściowych `inDegree`):
1. Budujemy listę sąsiedztwa `b -> a` oraz tablicę `inDegree[a]` (ile kursów trzeba ukończyć przed kursem `a`, czyli liczba jego wymagań wstępnych).
2. Wrzucamy do kolejki wszystkie kursy z `inDegree == 0` (nie mają wymagań wstępnych — możemy je zrobić od razu).
3. Wyjmujemy kurs `curr` z kolejki (`completed++`), zmniejszamy `inDegree[next]--` dla każdego sąsiada. Gdy `inDegree[next]` spadnie do `0`, wrzucamy go do kolejki.
4. Jeśli `completed == numCourses` → brak cyklu (`true`). Jeśli w kolejce zabrakło kursów, a `completed < numCourses` → reszta tkwi w cyklu (`false`)!

```java
public boolean canFinish(int numCourses, int[][] prerequisites) {
    List<List<Integer>> adj = new ArrayList<>();
    for (int i = 0; i < numCourses; i++) adj.add(new ArrayList<>());
    int[] inDegree = new int[numCourses];
    for (int[] p : prerequisites) {
        adj.get(p[1]).add(p[0]);
        inDegree[p[0]]++;
    }
    Queue<Integer> q = new ArrayDeque<>();
    for (int i = 0; i < numCourses; i++) {
        if (inDegree[i] == 0) q.offer(i);
    }
    int completed = 0;
    while (!q.isEmpty()) {
        int curr = q.poll();
        completed++;
        for (int next : adj.get(curr)) {
            if (--inDegree[next] == 0) q.offer(next);
        }
    }
    return completed == numCourses;
}
```
* **Czas:** $O(V + E)$ | **Pamięć:** $O(V + E)$
