# Zadanie 06b: LRU Cache od zera (klasyk backendowy!)

**Poziom:** Poziom 2 (Medium) | **Wzorzec:** HashMap + Doubly Linked List | **Język:** Java lub Kotlin

---

## Treść
Zaimplementuj strukturę `LRUCache(capacity: Int)` posiadającą metody:
* `get(key: Int): Int` — zwraca wartość lub `-1`, jeśli brak klucza; oznacza klucz jako **ostatnio użyty**.
* `put(key: Int, value: Int)` — wstawia lub aktualizuje wartość; jeśli przekroczono `capacity`, usuwa **najdawniej użyty (Least Recently Used)** wpis.

## Wymagania
* Obie metody muszą działać w czasie **$O(1)$**.
* **Nie używaj** `LinkedHashMap(capacity, 0.75f, true)` (z nadpisanym `removeEldestEntry`) — napisz własną listę dwukierunkową z dwoma strażnikami (`dummyHead`, `dummyTail`) i `HashMap<Int, Node>`.
* **Rozszerzenie:** napisz wariant thread-safe (pomyśl, dlaczego `ConcurrentHashMap` nie wystarczy przy `get()`, który też mutuje kolejność w liście!).
