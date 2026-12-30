---
title: SOLID — D: Dependency Inversion Principle (DIP)
topic: computer-science
tags:
  - solid
  - dip
  - di
  - architecture
updated: 2026-12-30
---

# D — Dependency Inversion Principle (Zasada Odwrócenia Zależności)

> *„Moduły wysokopoziomowe nie powinny zależeć od modułów niskopoziomowych — oba powinny zależeć od abstrakcji. Abstrakcje nie powinny zależeć od szczegółów — to szczegóły powinny zależeć od abstrakcji.”*

---

## 1. Częste pytanie na rozmowie: DIP vs DI vs IoC!

Kandydaci bardzo często mylą te trzy pojęcia:
* **DIP (Dependency Inversion Principle):** zasada projektowa mówiąca o **kierunku zależności** — logika biznesowa (domena) definiuje interfejs (port), np. `PaymentGateway`, i nie zna szczegółów Stripe/PayU ani konkretnego klienta HTTP.
* **IoC (Inversion of Control):** szersza koncepcja — nie Twój kod tworzy obiekty i steruje przepływem, tylko framework (np. kontener Springa).
* **DI (Dependency Injection):** technika dostarczania gotowych zależności z zewnątrz (najlepiej przez konstruktor), zamiast `new StripePaymentClient()` wewnątrz serwisu.

---

## 2. Przykład w Architekturze Heksagonalnej (Ports & Adapters)

```text
❌ Bez DIP:
[OrderService (domena)] ──zależy od──▶ [PostgresOrderJpaEntity / StripeHttpClient]
(zmiana biblioteki HTTP lub bazy wymusza zmiany w logice biznesowej!)

✅ Z DIP:
[OrderService (domena)] ──zależy od──▶ [interface OrderRepository / PaymentPort (w pakiecie domeny)]
                                                    ▲
                                                    │ implementuje
                                      [PostgresOrderAdapter / StripeAdapter (warstwa infrastruktury)]
```

Dzięki temu:
1. Logikę `OrderService` przetestujesz czystymi testami jednostkowymi w milisekundach (podstawiając prosty `InMemoryOrderRepository` — *Fake*, bez Springa i Postgresa).
2. Zamiana dostawcy płatności albo silnika zapisu nie dotyka reguł biznesowych.
