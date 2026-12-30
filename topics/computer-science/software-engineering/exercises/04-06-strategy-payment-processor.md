# Zadanie 04-06: Procesor płatności oparty o Strategy, ISP i DIP

**Dziedzina:** Inżynieria Oprogramowania (SOLID & Wzorce)  
**Język:** Java 21 lub Kotlin

---

## Treść zadania

Zaprojektuj moduł obsługi płatności wspierający 3 metody: `BLIK`, `CARD`, `BANK_TRANSFER`.

## Wymagania
1. Zdefiniuj czyste porty w warstwie domenowej (**DIP**) — np. `PaymentMethodHandler` z metodami `supports(PaymentMethod)` i `charge(PaymentRequest)`.
2. Zastosuj **ISP**: jeśli `BANK_TRANSFER` nie obsługuje natychmiastowych zwrotów synchronicznych (tylko `BLIK` i `CARD` implementują `Refundable`), nie zmuszaj przelewu do rzucania `UnsupportedOperationException` (**LSP**!). Rozdziel interfejsy na `Chargeable` i `Refundable`.
3. Napisz `PaymentOrchestrator`, który przyjmuje listę handlerów (jak w Springu) i obsługuje obciążenie oraz bezpieczny zwrot (rzucając domenowy wyjątek `RefundNotSupportedException`, jeśli metoda nie implementuje `Refundable`).
4. Pokryj całość testami jednostkowymi.
