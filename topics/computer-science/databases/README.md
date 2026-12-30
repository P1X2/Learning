# Bazy Danych (SQL, NoSQL, Cache i Hurtownie Analityczne)

Baza wiedzy z zakresu przechowywania danych — atomowe notatki per silnik i mechanizm, indywidualne zadania praktyczne oraz interaktywne quizy.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Temat | Plik | Zakres |
| :--- | :--- | :--- |
| **PostgreSQL: Indeksy i EXPLAIN** | [`01-postgresql-indexes-and-explain.md`](notes/01-postgresql-indexes-and-explain.md) | B-Tree, indeks złożony, Partial/Covering Index, czytanie `EXPLAIN ANALYZE` |
| **PostgreSQL: Transakcje i Locking** | [`02-postgresql-transactions-and-locking.md`](notes/02-postgresql-transactions-and-locking.md) | ACID, WAL, MVCC, poziomy izolacji, Optimistic vs Pessimistic locking |
| **JPA / Hibernate pod spodem** | [`03-jpa-hibernate-internals.md`](notes/03-jpa-hibernate-internals.md) | `PersistenceContext`, dirty checking, problem N+1, pułapka `JOIN FETCH` + `Pageable` |
| **Twierdzenie CAP i PACELC** | [`04-cap-and-pacelc-theorem.md`](notes/04-cap-and-pacelc-theorem.md) | CP vs AP, latencja vs spójność w bazach rozproszonych |
| **Redis (In-Memory)** | [`05-redis-in-memory.md`](notes/05-redis-in-memory.md) | Struktury (`ZSET`), Cache-Aside, Cache Stampede/Penetration, Eviction |
| **MongoDB (Dokumentowa)** | [`06-mongodb-document-db.md`](notes/06-mongodb-document-db.md) | BSON, Embedding vs Referencing, limit 16 MB, kiedy wybierać |
| **Apache Cassandra** | [`07-apache-cassandra.md`](notes/07-apache-cassandra.md) | Masterless ring, SSTables, Partition vs Clustering Key, `QUORUM` |
| **Chmurowe NoSQL** | [`08-cloud-nosql-cosmosdb-and-dynamodb.md`](notes/08-cloud-nosql-cosmosdb-and-dynamodb.md) | Azure Cosmos DB (RU/s, spójność), GCP Firestore/Bigtable, AWS DynamoDB |
| **BigQuery, OLTP vs OLAP** | [`09-bigquery-and-olap.md`](notes/09-bigquery-and-olap.md) | Składowanie kolumnowe, Partitioning/Clustering, unikanie `SELECT *`, macierz wyboru |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`01-postgres-indexes-and-explain.md`](exercises/01-postgres-indexes-and-explain.md)
* [`03-jpa-n-plus-one-repro-and-fix.md`](exercises/03-jpa-n-plus-one-repro-and-fix.md)
* [`05-redis-cache-aside-service.md`](exercises/05-redis-cache-aside-service.md)
* [`06-07-cassandra-and-mongo-data-modeling.md`](exercises/06-07-cassandra-and-mongo-data-modeling.md)

### Quizy interaktywne (`quizzes/`)
* [`01-03-quiz-sql-postgres-jpa.md`](quizzes/01-03-quiz-sql-postgres-jpa.md)
* [`04-09-quiz-nosql-redis-bigquery.md`](quizzes/04-09-quiz-nosql-redis-bigquery.md)
