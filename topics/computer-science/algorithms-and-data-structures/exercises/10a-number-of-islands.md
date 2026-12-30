# Zadanie 10a: Number of Islands (DFS / BFS na siatce 2D)

**Poziom:** Poziom 2 (Medium) | **Wzorzec:** Graphs / Matrix | **Język:** Java lub Kotlin

---

## Treść
Mając siatkę `grid` złożoną ze znaków `'1'` (ląd) i `'0'` (woda), policz liczbę wysp (komórki łączą się pionowo i poziomo).

## Wymagania
1. Zaimplementuj wersję z rekurencyjnym **DFS** oraz spróbuj napisać drugą wersję z iteracyjnym **BFS** (`ArrayDeque`), żeby uniknąć `StackOverflowError` na ogromnych siatkach.
2. Przetestuj: sama woda (`0`), jedna wielka wyspa (`1`), kilka wysp po przekątnej (nie łączą się!).
