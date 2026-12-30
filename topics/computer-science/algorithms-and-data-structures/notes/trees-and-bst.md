---
title: Drzewa binarne (Binary Tree), BST, DFS i BFS
topic: computer-science
tags:
  - data-structures
  - trees
  - bst
  - dfs
  - bfs
updated: 2026-12-30
---

# Drzewa Binarne, BST, DFS i BFS

Drzewa są najprostszym wprowadzeniem do **rekurencji** — bo każde poddrzewo wygląda dokładnie tak samo jak całe drzewo!

---

## 1. Podstawy i przechodzenie drzewa

* **DFS (Depth-First Search — w głąb):** schodzimy do liści, zanim wrócimy. Trzy porządki:
  * **Pre-order** (`node → left → right`): kopiowanie/serializacja drzewa.
  * **In-order** (`left → node → right`): na **BST** daje elementy **posortowane rosnąco**!
  * **Post-order** (`left → right → node`): obliczanie właściwości od dołu do góry (wysokość drzewa, usuwanie węzłów).
* **BFS (Breadth-First Search — wszerz / Level-Order):** przechodzimy poziom po poziomie przy użyciu kolejki `ArrayDeque`. Kluczowy trik: przed wewnętrzną pętlą zapisujesz `int levelSize = queue.size()`, żeby wiedzieć, ile węzłów należy do bieżącego poziomu!
* **BST (Binary Search Tree):** dla każdego węzła `node`: **całe lewe poddrzewo < `node.val` < całe prawe poddrzewo** (nie wystarczy sprawdzić tylko bezpośrednich dzieci `node.left` i `node.right` — częsta pułapka!).

---

## 2. Zadanie krok po kroku #1: *Maximum Depth of Binary Tree* (Easy)

**Tok myślenia:** głębokość drzewa o korzeniu `root` to `1 + max(głębokość lewego, głębokość prawego)`. Baza rekurencji: dla `null` zwracamy `0`.

```kotlin
fun maxDepth(root: TreeNode?): Int {
    if (root == null) return 0
    return 1 + maxOf(maxDepth(root.left), maxDepth(root.right))
}
```
* **Czas:** $O(n)$ | **Pamięć:** $O(h)$ (wysokość drzewa na stosie wywołań: $O(\log n)$ zbalansowane, $O(n)$ zdegenerowane).

---

## 3. Zadanie krok po kroku #2: *Validate Binary Search Tree* (Medium)

**Pułapka:** drzewo `[5, 1, 6, null, null, 3, 7]` ma `3 < 6`, ale `3` siedzi w **prawym** poddrzewie piątki, więc to **NIE** jest poprawne BST!  
**Rozwiązanie:** w rekurencji przekazujemy dopuszczalny przedział `(minVal, maxVal)` jako `Long` (żeby nie wybuchnąć na `Integer.MIN_VALUE` / `MAX_VALUE`!).

```java
public boolean isValidBST(TreeNode root) {
    return validate(root, Long.MIN_VALUE, Long.MAX_VALUE);
}

private boolean validate(TreeNode node, long min, long max) {
    if (node == null) return true;
    if (node.val <= min || node.val >= max) return false;
    return validate(node.left, min, node.val)
        && validate(node.right, node.val, max);
}
```
* **Czas:** $O(n)$ | **Pamięć:** $O(h)$
