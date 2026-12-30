# Zadanie 02a: Valid Anagram (Sprawdzanie anagramu)

**Poziom:** Poziom 0/1 | **Wzorzec:** Arrays & Hashing | **Język:** Java lub Kotlin

---

## Treść
Mając dwa napisy `s` i `t`, zwróć `true`, jeśli `t` jest anagramem `s` (zawiera dokładnie te same znaki w tej samej liczności), w przeciwnym razie `false`.

### Przykłady
* `s = "anagram"`, `t = "nagaram"` → `true`
* `s = "rat"`, `t = "car"` → `false`

## Wymagania i wskazówki
1. Szybki warunek brzegowy na starcie: jeśli `s.length != t.length`, od razu zwróć `false`.
2. Zaimplementuj wariant z tablicą `int[26]` (dla małych liter `a–z`, pamięć $O(1)$) oraz pomyśl, co byś zmienił, gdyby na wejściu mogły być znaki Unicode (`HashMap<Char, Int>`).
3. Złożoność docelowa: Czas $O(n)$, Pamięć $O(1)$ / $O(k)$.
