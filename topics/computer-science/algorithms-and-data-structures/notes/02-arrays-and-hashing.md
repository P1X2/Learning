---
title: Tablice, Dynamic Arrays i Hashing (HashMap / HashSet)
topic: computer-science
tags:
  - data-structures
  - arrays
  - hashmap
  - leetcode
updated: 2026-12-30
---

# Tablice, Dynamic Arrays i Hashing (`HashMap` / `HashSet`)

Absolutna podstawa rozmów — ok. 30–40% zadań Easy i wczesnych Medium opiera się na umiejętnym zamienieniu pętli w pętli ($O(n^2)$) na pojedyncze przejście z użyciem tablicy haszującej ($O(n)$).

---

## 1. Tablice i Listy Dynamiczne (`ArrayList` / `MutableList`)

* **Tablica (`int[]`, `IntArray`):** ciągły blok pamięci RAM o stałym rozmiarze.
  * Dostęp `arr[i]`: **$O(1)$** (procesor wylicza adres: `start + i * sizeof(element)`).
  * Wysoka szybkość w praktyce dzięki **CPU cache locality** (elementy leżą obok siebie).
* **Lista dynamiczna (`ArrayList`, `mutableListOf`):** pod spodem trzyma zwykłą tablicę. Gdy brakuje miejsca, alokuje nową, większą (w Javie $1{,}5\times$) i kopiuje zawartość ($O(n)$). Dzięki rzadkości tych kopii dodanie na koniec ma koszt **zamortyzowany $O(1)$**. Wstawienie na początek (`add(0, x)`) kosztuje **$O(n)$**, bo trzeba przesunąć wszystkie elementy.

---

## 2. `HashMap` i `HashSet` pod spodem

* **Idea:** klucz przepuszczany jest przez `hashCode()`, a wynik mapowany jest na numer bucketu (`index = hash & (capacity - 1)`).
* **Kolizje:** gdy dwa różne klucze trafią w ten sam bucket, tworzą listę wiązaną (w Javie `HashMap` przy dodaniu **9. elementu** do jednego bucketu — `> TREEIFY_THRESHOLD = 8` — i przy `capacity >= 64` zamienia listę w **drzewo czerwono-czarne**, skracając pesymistyczne wyszukiwanie z $O(n)$ do $O(\log n)$).
* **Złożoność:** `put`, `get`, `containsKey`, `remove` działają **średnio w $O(1)$**.

### Kiedy sięgasz po `HashMap` / `HashSet`?
* Chcesz sprawdzić w $O(1)$, **czy element już się pojawił** (`HashSet` — np. *Contains Duplicate*).
* Chcesz **zliczyć częstość wystąpień** znaków/liczb (`Map<T, Int>` — np. *Valid Anagram*, *Top K*).
* Chcesz zapamiętać **wartość -> jej indeks** (*Two Sum*).
* Chcesz **pogrupować** obiekty według wspólnego klucza (*Group Anagrams*).

---

## 3. Zadanie krok po kroku #1: *Two Sum* (Easy)

**Problem:** Mając tablicę `nums` i liczbę `target`, zwróć indeksy dwóch różnych elementów sumujących się do `target`.

### Tok myślenia:
1. Zamiast sprawdzać wszystkie pary $(i, j)$ w $O(n^2)$, idę po tablicy raz.
2. Stojąc na liczbie `x = nums[i]`, dokładnie wiem, jakiej drugiej liczby potrzebuję: `need = target - x`.
3. Pytam mapę `seen` (`wartość -> indeks`): *„Czy `need` było wcześniej?”*. Jeśli tak → mam odpowiedź od razu! Jeśli nie → zapisuję `seen[x] = i`.

```kotlin
fun twoSum(nums: IntArray, target: Int): IntArray {
    val seen = HashMap<Int, Int>() // wartość -> indeks
    for (i in nums.indices) {
        val need = target - nums[i]
        val matchIdx = seen[need]
        if (matchIdx != null) return intArrayOf(matchIdx, i)
        seen[nums[i]] = i
    }
    throw IllegalArgumentException("No solution")
}
```
* **Czas:** $O(n)$ | **Pamięć:** $O(n)$

---

## 4. Zadanie krok po kroku #2: *Group Anagrams* (Medium)

**Problem:** Pogrupuj słowa będące anagramami: `["eat","tea","tan","ate","nat","bat"]`.

### Tok myślenia:
1. Dwa słowa są anagramami wtedy i tylko wtedy, gdy mają identyczny zbiór liter i ich liczności.
2. Potrzebuję **wspólnego klucza** dla całej grupy:
   * Sposób A (prostszy): posortowane litery słowa (`"eat"` → `"aet"`). Koszt klucza dla słowa długości $k$: $O(k \log k)$.
   * Sposób B (optymalny dla małych liter a-z): tablica `int[26]` zliczająca litery zamieniona na podpis np. `"#1#0#0#0#1..."`. Koszt $O(k)$.

```java
public List<List<String>> groupAnagrams(String[] strs) {
    Map<String, List<String>> groups = new HashMap<>();
    for (String word : strs) {
        int[] freq = new int[26];
        for (char c : word.toCharArray()) freq[c - 'a']++;
        String key = Arrays.toString(freq);
        groups.computeIfAbsent(key, k -> new ArrayList<>()).add(word);
    }
    return new ArrayList<>(groups.values());
}
```
* **Czas:** $O(n \cdot k)$ (gdzie $n$ = liczba słów, $k$ = maks. długość słowa) | **Pamięć:** $O(n \cdot k)$
