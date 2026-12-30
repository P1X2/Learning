# Zadanie 03: Projekt architektury Chmurowej (PDF Pipeline w GCP i AWS)

**Dziedzina:** Chmura (AWS / GCP)

---

## Scenariusz
Projektujesz serwis przyjmujący 50 000 faktur PDF dziennie (do 20 MB każda) od użytkowników. System ma asynchronicznie wyciągać tekst/kwoty z PDF i generować miesięczne raporty finansowe.

## Wymagania
Rozrysuj (w Obsidian Canvas / Excalidraw lub ASCII w `interviews/inbox/`) dwa równoważne warianty architektury:
1. **Wariant GCP:** Cloud Run + Cloud Storage (Pre-signed URL) + Cloud Pub/Sub + Cloud SQL + BigQuery.
2. **Wariant AWS:** ECS Fargate + S3 (Pre-signed URL) + SQS + RDS + Redshift/Athena.
3. Uzasadnij, dlaczego upload plików nie powinien przechodzić przez aplikację backendową.
