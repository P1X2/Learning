---
title: SOLID — S: Single Responsibility Principle (SRP)
topic: computer-science
tags:
  - solid
  - srp
  - clean-code
updated: 2026-12-30
---

# S — Single Responsibility Principle (Zasada Jednej Odpowiedzialności)

> *„Klasa (lub moduł) powinna mieć tylko jeden powód do zmiany.”* — Robert C. Martin

Najczęstszy błąd początkujących to rozumienie SRP jako *„klasa powinna robić tylko jedną rzecz i mieć jedną metodę”*. To nieprawda! **Powód do zmiany = jeden aktor biznesowy / jedna spójna odpowiedzialność**, która zmienia się z jednego powodu.

---

## 1. Jak rozpoznać łamanie SRP?

* Nazwy klas w stylu `OrderManager`, `UserUtils`, `MainService` z 15 wstrzykniętymi zależnościami i 800 liniami kodu.
* W jednej klasie mieszają się: walidacja biznesowa, zapytania SQL/JPA, formatowanie PDF/HTML oraz wysyłka maili/Kafki.
* Jeśli dział księgowości chce zmienić format faktury, a dział bezpieczeństwa chce zmienić sposób walidacji tokenu — oba zespoły edytują **ten sam plik** (konflikty w Gicie, regresje w niezwiązanej logice).

---

## 2. Antyprzykład vs Poprawny projekt (Kotlin / Java)

```kotlin
// ❌ Łamie SRP: 3 różne powody do zmiany w jednej klasie
class OrderService(
    private val repo: OrderRepository,
    private val javaMailSender: MailSender
) {
    fun placeOrder(cmd: PlaceOrderCommand) {
        // 1. Logika biznesowa (kalkulacja rabatów)
        val total = calculateDiscountedTotal(cmd)
        // 2. Zapis do bazy
        val order = repo.save(Order(total = total))
        // 3. Generowanie HTML maila i wysyłka SMTP
        val html = "<h1>Order ${order.id}</h1>"
        javaMailSender.send(cmd.email, html)
    }
}
```

```kotlin
// ✅ Zgodne z SRP: podział na spójne role
class PlaceOrderUseCase(
    private val discountPolicy: DiscountPolicy,
    private val orderRepository: OrderRepository,
    private val orderNotifier: OrderNotifier
) {
    fun execute(cmd: PlaceOrderCommand): Order {
        val total = discountPolicy.apply(cmd.items, cmd.customerTier)
        val saved = orderRepository.save(Order(total = total))
        orderNotifier.notifyPlaced(saved, cmd.email)
        return saved
    }
}
```

---

## 3. Pułapka „nadmiernego rozdrobnienia”

Nie popadaj w skrajność (*over-engineering*): jeśli logika generowania raportu ma 3 krótkie pomocnicze funkcje prywatne wspierające **jedną** zmianę formatu raportu, trzymanie ich w jednej klasie `ReportGenerator` nadal spełnia SRP. Rozbijasz dopiero wtedy, gdy pojawiają się **niezależne osie zmian** (np. pobieranie danych z DB vs renderowanie PDF vs wysyłka HTTP).
