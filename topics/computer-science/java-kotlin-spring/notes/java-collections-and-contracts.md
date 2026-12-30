---
title: Kolekcje Java, kontrakt equals/hashCode i HashMap pod spodem
topic: computer-science
tags:
  - java
  - collections
  - hashmap
updated: 2026-12-30
---

# Kolekcje Java i kontrakt `equals` / `hashCode`

---

## 1. Kontrakt `equals()` i `hashCode()`

1. Jeśli `a.equals(b) == true`, to **`a.hashCode() == b.hashCode()` MUSI być prawdą**.
2. Jeśli `a.hashCode() == b.hashCode()`, obiekty **nie muszą** być równe (kolizja hashy).
3. Jeśli nadpiszesz `equals()`, **zawsze musisz nadpisać `hashCode()`** (w przeciwnym razie `HashMap` i `HashSet` będą traktować dwa równe logicznie obiekty jako zupełnie różne!).
4. **Pułapka mutowalnych kluczy:** jeśli włożysz obiekt `User` do `HashMap` i zmienisz jego pole używane w `hashCode()`, `map.get(user)` policzy nowy hash, zajrzy do innego bucketu i zwróci `null`! Klucze map powinny być **niemutowalne** (`String`, `UUID`, `record`).

---

## 2. `HashMap` vs `ConcurrentHashMap`

* **`HashMap` (od Java 8):** tablica bucketów (domyślnie `16`, `loadFactor = 0.75`). Przy >75% zapełnienia następuje *rehashing* (podwojenie tablicy). Gdy do jednego bucketu z 8 elementami trafi **9. kolizyjny element** (`> TREEIFY_THRESHOLD = 8`, przy tablicy min. 64), lista wiązana zamienia się w **drzewo czerwono-czarne** ($O(n) \to O(\log n)$). Nie jest bezpieczna wątkowo!
* **`ConcurrentHashMap`:**
  * Odczyty są w większości bez blokad (`volatile`).
  * Zapisy używają **CAS** (dla pustego bucketu) oraz `synchronized` wyłącznie na **pierwszym węźle pojedynczego bucketu** — zamiast blokować całą mapę jak `Collections.synchronizedMap`.
  * **Nie akceptuje kluczy ani wartości `null`** (aby uniknąć niejednoznaczności w kodzie wielowątkowym: czy `map.get(k) == null` znaczy „brak klucza”, czy „wartość jest null”).
  * **Uwaga:** pojedyncze `get`/`put` są atomowe, ale sekwencja `if (!map.containsKey(k)) map.put(k, v)` **nie jest atomowa** — używaj `computeIfAbsent` lub `merge`!

---

## 3. `ArrayList` vs `LinkedList`

* `ArrayList` opiera się na ciągłej tablicy ($O(1)$ odczyt po indeksie, świetne *CPU cache locality*, zamortyzowane $O(1)$ na końcu).
* `LinkedList` ma narzut 24+ bajtów na każdy węzeł `Node` i $O(n)$ dostęp po indeksie — w ponad 99% przypadków na backendzie wygrywa `ArrayList` (lub `ArrayDeque` do stosu/kolejki).
