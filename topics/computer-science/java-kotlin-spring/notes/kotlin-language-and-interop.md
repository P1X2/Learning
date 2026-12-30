---
title: Kotlin w backendzie — idiomy, typy i interop z Javą
topic: computer-science
tags:
  - kotlin
  - interop
  - backend
updated: 2026-12-30
---

# Kotlin w backendzie i interop z Javą

---

## 1. Fundamenty języka

* **Null-safety:** `String` vs `String?`. Operatory `?.`, Elvis `?:`, bezpieczne rzutowanie `as?`, unikanie `!!` w kodzie produkcyjnym.
* **`val` vs `var`:** `val` to referencja tylko do odczytu (nie gwarantuje głębokiej niemutowalności kolekcji — `val list = mutableListOf(1)` nadal pozwala modyfikować zawartość; używaj `listOf()` dla read-only).
* **`data class` vs `sealed class / interface`:**
  * `data class` generuje `equals`/`hashCode`/`toString`/`copy`/`componentN` — **nigdy nie używaj `data class` jako encji JPA (`@Entity`)!** (Jest `final`, `toString()` uruchamia leniwe relacje, a `equals`/`hashCode` na mutowalnych polach psuje `Set`). Dla encji JPA używaj zwykłej `class` **razem z** pluginami `kotlin-jpa` (bezargumentowy konstruktor) i `all-open` (dla proxy Hibernate), a w `equals`/`hashCode` przy `@GeneratedValue` ID stosuj stały `hashCode()` (np. `javaClass.hashCode()`) + porównanie `id != null && id == other.id` lub niemutowalny klucz biznesowy.
  * `sealed` pozwala na wyczerpujący `when` sprawdzany przez kompilator.
* **`inline` i `reified`:** obchodzi *type erasure* na JVM — w ciele funkcji `inline fun <reified T>` masz pełny dostęp do `T::class.java` (częste w mapperach JSON / Jackson `readValue<T>`).
* **Scope functions (`let`, `run`, `with`, `apply`, `also`):**
  * Zwracają **obiekt** odbiorcy: `apply` (`this`, konfiguracja obiektu) i `also` (`it`, efekty uboczne jak logowanie).
  * Zwracają **wynik lambdy**: `let` (`it`, szczególnie w `value?.let { ... }`), `run` (`this`, wywoływane jako extension) oraz `with(obj) { ... }` (`this`, przekazywane jako argument).

---

## 2. Pułapki interop Java ↔ Kotlin

1. **Platform Types (`String!`):** wywołanie metody Javy bez `@Nullable`/`@NotNull` zwraca typ platformowy. Przypisanie go bezpośrednio do nie-nullowalnego `val x: String` może rzucić NPE w runtime na granicy wywołania — zawsze ostrożnie konwertuj do `String?` przy zewnętrznych bibliotekach Javy.
2. **Wyjątki *checked*:** Kotlin nie ma checked exceptions. Jeśli kod Javy woła funkcję Kotlina i ma złapać wyjątek checked, musisz dodać `@Throws(IOException::class)`.
3. **Domyślne parametry:** Java ich nie widzi bez adnotacji `@JvmOverloads`.
4. **Domyślna `final`ność klas:** klasy w Kotlinie są `final`, a Spring AOP (CGLIB) wymaga otwartych klas dla `@Service`/`@Configuration` — załatwia to plugin `kotlin-spring` (`all-open`).
