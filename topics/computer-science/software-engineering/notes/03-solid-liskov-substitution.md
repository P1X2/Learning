---
title: SOLID — L: Liskov Substitution Principle (LSP)
topic: computer-science
tags:
  - solid
  - lsp
  - oop
updated: 2026-12-30
---

# L — Liskov Substitution Principle (Zasada Podstawienia Liskov)

> *„Obiekty klasy bazowej powinno dać się zastąpić obiektami dowolnej jej podklasy bez psucia poprawności działania programu.”* — Barbara Liskov

LSP dotyczy **kontraktu zachowania**, a nie tylko zgodności typów dla kompilatora. Jeśli dziedziczysz po klasie lub implementujesz interfejs, ale rzucasz `UnsupportedOperationException` albo cicho zmieniasz sens metody — łamiesz LSP.

---

## 1. Klasyczne przykłady naruszenia LSP w Java / Kotlin

1. **`UnsupportedOperationException` w podklasie (klasyk w `java.util`!):**
   * `List.of("a", "b")` czy `Arrays.asList(...)` implementuje interfejs `List`, ale wywołanie `.add("c")` rzuca `UnsupportedOperationException`. Konsument oczekujący `List` zakłada, że może dodawać elementy — w Kotlinie rozwiązano to lepiej rozdzielając `List` (read-only) od `MutableList`.
2. **Prostokąt i Kwadrat:**
   * Matematycznie kwadrat *jest* prostokątem, ale w kodzie mutowalny `Rectangle` pozwala niezależnie ustawić `setWidth(5)` i `setHeight(10)` oczekując pola `50`. Jeśli `Square` dziedziczy po `Rectangle` i nadpisuje `setWidth` tak, by zmieniało też `height`, kod testujący `Rectangle` dostaje pole `100` zamiast `50` — **błąd semantyczny**.
3. **Wzmacnianie warunków wstępnych / rzucanie niespodziewanych wyjątków:**
   * Interfejs `PaymentGateway` gwarantuje obsługę płatności od `1.00 PLN`, ale jedna z implementacji rzuca błąd dla kwot poniżej `50.00 PLN` bez informacji w kontrakcie.

---

## 2. Jak naprawiać naruszenia LSP?

* Preferuj **kompozycję zamiast dziedziczenia** (*Composition over Inheritance*).
* Jeśli podklasa nie wspiera części operacji (np. `ReadOnlyRepository` nie wspiera `save()`), **nie dziedzicz po `CrudRepository`** — wydziel mniejsze interfejsy (łączenie LSP z [ISP](04-solid-interface-segregation.md)).
* Nie zmieniaj znaczenia wartości zwracanych (np. jedna implementacja zwraca `null`, inna pustą listę, inna rzuca wyjątek przy braku wyniku).
