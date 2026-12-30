# Zadanie 01-02: Refaktoryzacja „God Service” pod SRP i OCP

**Dziedzina:** Inżynieria Oprogramowania (SOLID)  
**Język:** Java 21 lub Kotlin

---

## Treść zadania

Masz poniższy fragment klasy łamiący zasady **SRP** i **OCP**. Przepisz go na czysty, modularny projekt z testami jednostkowymi (bez podnoszenia Springa!).

```java
public class InvoiceProcessor {
    public void process(String invoiceType, double amount, String customerEmail) {
        double tax = 0;
        if ("PL".equals(invoiceType)) {
            tax = amount * 0.23;
        } else if ("DE".equals(invoiceType)) {
            tax = amount * 0.19;
        } else if ("B2B_EU".equals(invoiceType)) {
            tax = 0;
        }
        double total = amount + tax;
        String pdfContent = "INVOICE TOTAL: " + total;
        // symulacja zapisu do bazy
        System.out.println("Saving to DB: " + pdfContent);
        // symulacja wysyłki maila
        System.out.println("Sending email to " + customerEmail);
    }
}
```

## Wymagania
1. Zastosuj **BigDecimal** zamiast `double` dla pieniędzy (klasyk na rozmowach finansowych!).
2. Wydziel kalkulację podatku jako strategię (**OCP** + **Strategy**) tak, by dodanie nowego kraju (np. `FR` — 20%) nie wymagało modyfikacji `InvoiceProcessor`.
3. Rozdziel generowanie treści, zapis (port `InvoiceRepository` — **DIP**) oraz powiadomienie (`InvoiceNotifier` — **SRP**).
4. Napisz testy jednostkowe z użyciem `Fake` albo `Mock` weryfikujące `PL`, `DE`, `B2B_EU` oraz próbę podania nieobsługiwanego typu faktury.
