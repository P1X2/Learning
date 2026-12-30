# Zadanie 10b: Course Schedule (Wykrywanie cyklu / Topological Sort)

**Poziom:** Poziom 2 (Medium) | **Wzorzec:** Graphs / Topological Sort | **Język:** Java lub Kotlin

---

## Treść
Masz `numCourses` kursów ponumerowanych `0..numCourses-1` oraz listę zależności `[a, b]` („aby zrobić `a`, musisz najpierw zrobić `b`”). Zwróć `true`, jeśli możesz ukończyć wszystkie kursy, albo `false` jeśli istnieje cykliczna zależność.

## Wymagania
1. Zbuduj listę sąsiedztwa i tablicę `inDegree` (algorytm Kahna z kolejką `ArrayDeque`).
2. Przetestuj przypadek prostego łańcucha `[[1,0]]` (`true`), cyklu `[[1,0], [0,1]]` (`false`) oraz grafu z odseparowanymi wyspami zależności.
