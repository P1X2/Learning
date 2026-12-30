---
title: Quiz interaktywny — SOLID, Wzorce Projektowe i Testowanie
topic: computer-science
tags:
  - quiz
  - solid
  - design-patterns
  - testing
updated: 2026-12-30
---

# Quiz: SOLID, Wzorce Projektowe i Testowanie

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź użytkownika, oceń ją (wskaż co było trafne, a czego zabrakło wg kryteriów) i dopiero przejdź do kolejnego pytania. Nie wyświetlaj wszystkich pytań naraz.

---

## Bank pytań (8 pytań)

1. **[SRP]** Czym jest „powód do zmiany” w zasadzie Single Responsibility Principle? Podaj przykład z aplikacji Spring Boot, w którym klasa ma tylko jedną metodę publiczną, a mimo to łamie SRP.
   * *Kryteria oceny:* rozróżnienie między „1 metoda/1 rzecz” a „1 aktor/oś zmiany”; przykład np. mieszania logiki domenowej, SQL i formatowania maila/PDF w jednej metodzie.
2. **[OCP]** Jak w Spring Boocie realizuje się Open/Closed Principle, gdy pojawia się nowy typ powiadomienia lub nowy parser plików, bez edycji klasy wywołującej?
   * *Kryteria oceny:* wspólny interfejs + wstrzyknięcie `List<Strategy>` (i zbudowanie `Map<Type, Strategy>` w konstruktorze) lub `Map<String, Strategy>` (klucz = nazwa beana).
3. **[LSP]** Dlaczego kwadrat dziedziczący po mutowalnym prostokącie (albo `List.of()` rzucające `UnsupportedOperationException` na `.add()`) łamie zasadę podstawienia Liskov?
   * *Kryteria oceny:* LSP dotyczy kontraktu zachowania, nie tylko typów; kod klienta zakładający zachowanie klasy bazowej psuje się w runtime.
4. **[ISP]** Czym grozi tzw. *fat interface* (np. jeden interfejs łączący odczyt, zapis i administrację) przy pisaniu testów i pod kątem LSP?
   * *Kryteria oceny:* wymuszanie pustych metod / `UnsupportedOperationException`, zbędne zależności w testach i modułach tylko do odczytu.
5. **[DIP vs DI vs IoC]** Wyjaśnij własnymi słowami różnicę między Dependency Inversion Principle (DIP), Dependency Injection (DI) i Inversion of Control (IoC).
   * *Kryteria oceny:* DIP = kierunek zależności (obie strony zależą od abstrakcji/portu należącego do domeny); DI = technika wstrzykiwania zależności z zewnątrz; IoC = oddanie sterowania cyklem życia obiektów kontenerowi/frameworkowi.
6. **[Wzorce — Proxy vs Decorator]** Czym różni się wzorzec Proxy od Dekoratora (cel i użycie w backendzie)?
   * *Kryteria oceny:* Proxy kontroluje dostęp / dodaje aspekty techniczne (np. Spring AOP `@Transactional`, lazy loading) często przezroczysto dla klienta; Dekorator dynamicznie dokłada nowe warstwy odpowiedzialności biznesowej/funkcjonalnej (np. kompresja/buforowanie strumienia).
7. **[Wzorce — Singleton]** Czym różni się wzorzec Singleton (GoF) od domyślnego scope'u `singleton` beana w Springu?
   * *Kryteria oceny:* GoF = 1 instancja per ClassLoader (prywatny konstruktor, globalny stan, trudne testy); Spring singleton = 1 instancja per `ApplicationContext` zarządzana przez kontener DI.
8. **[Testy — Test Doubles]** Jaka jest różnica między **Stubem**, **Mockiem** a **Fake'iem**? Kiedy użyjesz Fake'a zamiast Mocka?
   * *Kryteria oceny:* Stub zwraca ustalone dane; Mock dodatkowo weryfikuje wywołania (`verify`); Fake ma działającą uproszczoną logikę (np. `InMemoryRepository`), zmniejszając kruchość testów przy refaktoringu.
