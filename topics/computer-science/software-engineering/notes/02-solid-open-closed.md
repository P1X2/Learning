---
title: SOLID — O: Open/Closed Principle (OCP)
topic: computer-science
tags:
  - solid
  - ocp
  - design-patterns
updated: 2026-12-30
---

# O — Open/Closed Principle (Zasada Otwarte–Zamknięte)

> *„Elementy oprogramowania (klasy, moduły, funkcje) powinny być otwarte na rozszerzenia, ale zamknięte na modyfikacje.”*

W praktyce: gdy biznes dodaje **nowy typ płatności**, **nowy rodzaj powiadomienia** albo **nową regułę rabatu**, powinieneś dopisać **nową klasę** implementującą wspólny kontrakt, zamiast dopisywać kolejnego `else if` w dziesięciu miejscach w istniejącym, przetestowanym kodzie.

---

## 1. Antyprzykład vs Rozwiązanie (Spring + Java/Kotlin)

```java
// ❌ Łamie OCP: każde nowe źródło eksportu zmusza do edycji klasy i jej testów
public byte[] export(ReportData data, String format) {
    if ("PDF".equals(format)) {
        return renderPdf(data);
    } else if ("CSV".equals(format)) {
        return renderCsv(data);
    }
    // jutro dojdzie XLSX, potem JSON...
    throw new IllegalArgumentException("Unknown format");
}
```

```java
// ✅ Zgodne z OCP: interfejs + mapa strategii wstrzykiwana przez Springa
public interface ReportExporter {
    ExportFormat supportedFormat();
    byte[] export(ReportData data);
}

@Service
public class ReportExportFacade {
    private final Map<ExportFormat, ReportExporter> exporters;

    public ReportExportFacade(List<ReportExporter> exporterList) {
        this.exporters = exporterList.stream()
            .collect(Collectors.toMap(ReportExporter::supportedFormat, Function.identity()));
    }

    public byte[] export(ReportData data, ExportFormat format) {
        ReportExporter exporter = exporters.get(format);
        if (exporter == null) throw new IllegalArgumentException("Unsupported: " + format);
        return exporter.export(data);
    }
}
```

Gdy jutro dojdzie `XlsxReportExporter` oznaczony jako `@Component`, **nie dotykasz ani jednej linijki** w `ReportExportFacade`!

---

## 2. Kiedy NIE stosować OCP na siłę?

Jeśli masz stały zbiór przypadków, który prawie nigdy się nie zmienia (albo w Kotlinie modelujesz zamkniętą domenę przez `sealed interface`, gdzie właśnie **chcesz**, by kompilator krzyczał w `when`, gdy dodasz nowy stan), prosty `switch`/`when` w jednym miejscu jest czytelniejszy niż 6 klas i interfejsów. OCP stosuj na realnych punktach zmienności domeny.
