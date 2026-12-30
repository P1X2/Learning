---
title: Quiz interaktywny — Big-O i Struktury Danych
topic: computer-science
tags:
  - quiz
  - big-o
  - data-structures
updated: 2026-12-30
---

# Quiz: Złożoność Big-O i Podstawowe Struktury Danych

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź użytkownika, oceń ją i wyjaśnij braki przed przejściem do następnego pytania.

---

## Bank pytań (7 pytań)

1. **[Big-O]** Co jest szybsze dla $n = 100\,000$: dwie niezależne pętle `for` jedna po drugiej, czy jedna pętla `for`, wewnątrz której wywołujesz `arrayList.contains(x)`? Dlaczego?
   * *Kryteria:* dwie pętle = $O(n)$, `contains` w pętli = $O(n^2)$ przez liniowy skan `ArrayList`.
2. **[Limity `n`]** Treść zadania mówi `1 <= nums.length <= 200_000`. Jakie złożoności czasowe przejdą testy, a jakie dostaną Time Limit Exceeded?
   * *Kryteria:* przejdzie $O(n)$ lub $O(n \log n)$; $O(n^2)$ odpadnie ($4 \cdot 10^{10}$ operacji).
3. **[ArrayList vs LinkedList]** Dlaczego w praktyce `ArrayList` prawie zawsze wygrywa z `LinkedList`, nawet przy przeglądaniu dużych list?
   * *Kryteria:* ciągły blok RAM i *CPU cache locality* vs *pointer chasing* + narzut pamięciowy węzłów `Node`; ponadto dojście do $k$-tego elementu w `LinkedList` to i tak $O(n)$.
4. **[HashMap pod spodem]** Jak `HashMap` w Javie radzi sobie z kolizjami, i kiedy lista w buckecie zamienia się w drzewo?
   * *Kryteria:* `hashCode()` → bucket; kolizje w liście wiązanej → powyżej 8 elementów (przy wstawieniu **9. elementu** do bucketu i `capacity >= 64`) drzewo czerwono-czarne ($O(n) \to O(\log n)$).
5. **[Stack / Queue]** Dlaczego na rozmowach w Javie używamy `ArrayDeque` zamiast `java.util.Stack`?
   * *Kryteria:* `Stack` dziedziczy po `Vector` (zbędne `synchronized` na każdej operacji) i jest przestarzały; `ArrayDeque` jest oparty na tablicy cyklicznej bez locków.
6. **[Heap]** Jak znaleźć **10 największych** liczb w strumieniu miliona elementów — użyjesz Min-Heap czy Max-Heap o rozmiarze 10? Wyjaśnij dlaczego.
   * *Kryteria:* **Min-Heap** o rozmiarze 10 — na szczycie siedzi próg wejścia do TOP 10 (najmniejsza z 10 największych), wstawianie w $O(\log 10) = O(1)$.
7. **[Pamięć rekurencji]** Jeśli funkcja rekurencyjna nie alokuje żadnej mapy ani tablicy, dlaczego jej złożoność pamięciowa nie wynosi $O(1)$?
   * *Kryteria:* pamięć stosu wywołań (**Call Stack**) równa maksymalnej głębokości rekurencji $O(H)$.
