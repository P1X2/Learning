---
title: Nowoczesna Java (17 / 21) — Records, Sealed Classes, Pattern Matching, Streams
topic: computer-science
tags:
  - java
  - java-17
  - java-21
  - streams
updated: 2026-12-30
---

# Nowoczesna Java (17 / 21)

---

## 1. `record` i `sealed` + Pattern Matching (Java 17/21)

* **`record`:** zwięzła, **niemutowalna** klasa danych (generuje prywatne pola `final`, konstruktor kanoniczny, akcesory `x.name()`, `equals`, `hashCode`, `toString`). Nie może dziedziczyć po innej klasie, ale może implementować interfejsy i mieć walidację w *compact constructor*. Idealna na DTO i *Value Objects* (zła jako encja JPA!).
* **`sealed interface / class ... permits A, B`:** jawnie zamyka hierarchię typów. Pozwala na wyczerpujący **Pattern Matching w `switch`** (Java 21) — kompilator pilnuje, czy obsłużyłeś wszystkie dozwolone podtypy bez pisania `default`:

```java
sealed interface PaymentResult permits Success, Declined {}
record Success(String txId) implements PaymentResult {}
record Declined(String reason) implements PaymentResult {}

String message = switch (result) {
    case Success(var txId) -> "Paid: " + txId;
    case Declined(var reason) -> "Failed: " + reason;
};
```

---

## 2. Streams API — pułapki na rozmowach

1. **Lazy evaluation:** operacje pośrednie (`filter`, `map`, `flatMap`) nie wykonują się dopóki nie wywołasz operacji terminalnej (`toList()`, `collect()`, `anyMatch()`).
2. **Jednorazowość:** zużytego strumienia nie da się użyć ponownie (`IllegalStateException: stream has already been operated upon`).
3. **Pułapka `parallelStream()`:** wszystkie wywołania `parallelStream()` domyślnie dzielą **jedną globalną pulę `ForkJoinPool.commonPool()`** (rozmiar = `CPU cores - 1`). Jeśli wrzucisz tam blokujące zapytanie HTTP albo do bazy danych, zablokujesz wątki całej aplikacji!
4. **Java 16+ `.toList()` vs `Collectors.toList()`:** `.toList()` zwraca **niemodyfikowalną** listę (i pozwala na `null` w elementach, w przeciwieństwie do `List.of()`).
