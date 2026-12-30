# Zadanie 08: Reverse Linked List & Cycle Detection

**Poziom:** Poziom 1 | **Wzorzec:** Linked List | **Język:** Java lub Kotlin

---

## Treść
Zdefiniuj własną klasę `ListNode(var val: Int, var next: ListNode? = null)` i napisz dwie metody:
1. `reverseList(head: ListNode?): ListNode?` — odwraca listę w $O(1)$ pamięci.
2. `hasCycle(head: ListNode?): Boolean` — wykrywa cykl za pomocą algorytmu `slow` / `fast` w $O(1)$ pamięci.

## Przypadki testowe
* Lista pusta `null`, 1 węzeł `[1]`, 4 węzły `[1,2,3,4]`, lista z cyklem wracającym do ogona lub do głowy.
