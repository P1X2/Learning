# Zadanie 06-07: Modelowanie danych pod Cassandrę i MongoDB

**Dziedzina:** Bazy Danych (NoSQL)

---

## Scenariusz
Projektujesz historię powiadomień użytkowników (`user_id`, `notification_id`, `channel` [`EMAIL`/`PUSH`/`SMS`], `created_at`, `title`, `body`, `is_read`). Wymagania zapytań:
* **Q1:** Pobierz 20 najnowszych powiadomień użytkownika `X` posortowanych od najnowszego.
* **Q2:** Pobierz powiadomienia użytkownika `X` tylko z kanału `EMAIL` z ostatnich 7 dni.

## Wymagania (rozpisz w kodzie CQL/JSON lub w notatce w `inbox/`)
1. **Apache Cassandra:** napisz definicję `CREATE TABLE` dla Q1 i Q2 (zdecyduj, czy potrzebujesz **dwóch tabel** przy Query-Driven Modeling, jakie będą `Partition Key` i `Clustering Key`, oraz jak zapobiegniesz *Hot/Huge Partition*, jeśli użytkownik dostaje miliony powiadomień rocznie — podpowiedź: dodaj `month`/`year_month` do Partition Key!).
2. **MongoDB:** zaproponuj strukturę kolekcji `notifications` (osobny dokument per powiadomienie vs tablica w dokumencie użytkownika — uzasadnij w kontekście limitu 16 MB) oraz zaprojektuj indeks złożony obsługujący Q1 i Q2.
