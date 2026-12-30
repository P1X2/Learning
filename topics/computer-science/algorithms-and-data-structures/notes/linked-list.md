---
title: Listy wiązane (Linked List) — Dummy Node i Fast/Slow Pointers
topic: computer-science
tags:
  - data-structures
  - linked-list
  - leetcode
updated: 2026-12-30
---

# Listy wiązane (`LinkedList`)

W zadaniach rekrutacyjnych prawie zawsze dostajesz własny węzeł `ListNode(val, next)`. Dostęp do $k$-tego elementu trwa **$O(n)$**, ale przepięcie wskaźnika `next` (gdy już stoisz na węźle) trwa **$O(1)$**.

---

## Dwie techniki, które rozwiązują 90% zadań z Linked List

1. **Dummy Node (sztuczny węzeł przed `head`):** tworzysz `val dummy = ListNode(0); dummy.next = head` i zwracasz `dummy.next`. Dzięki temu **nigdy** nie musisz pisać osobnych `if`ów dla usuwania lub wstawiania na samym początku listy!
2. **Fast & Slow Pointers (algorytm Floyda — żółw i zając):**
   * `slow` idzie o 1 krok (`slow = slow.next`), `fast` idzie o 2 kroki (`fast = fast.next.next`).
   * **Znajdowanie środka listy:** gdy `fast` dojdzie do końca, `slow` stoi dokładnie w połowie!
   * **Wykrywanie cyklu:** jeśli lista ma cykl, `fast` dogoni `slow` i się spotkają (`slow == fast`). Jeśli `fast == null || fast.next == null`, cyklu nie ma.

---

## Zadanie krok po kroku: *Reverse Linked List* (Easy)

**Problem:** Odwróć listę jednokierunkową `1 -> 2 -> 3 -> null` w `3 -> 2 -> 1 -> null` w $O(1)$ pamięci.

### Tok myślenia (3 wskaźniki: `prev`, `curr`, `nextTemp`):
Na każdym węźle `curr` musimy zrobić **4 kroki w ścisłej kolejności**, żeby nie zgubić reszty listy:
1. Zapamiętaj `nextTemp = curr.next` (zanim utniesz połączenie!).
2. Odwróć strzałkę: `curr.next = prev`.
3. Przesuń `prev = curr`.
4. Przesuń `curr = nextTemp`.

```kotlin
fun reverseList(head: ListNode?): ListNode? {
    var prev: ListNode? = null
    var curr = head
    while (curr != null) {
        val nextTemp = curr.next
        curr.next = prev
        prev = curr
        curr = nextTemp
    }
    return prev
}
```
* **Czas:** $O(n)$ | **Pamięć:** $O(1)$
