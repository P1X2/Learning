# Bazy Danych (SQL, NoSQL, Cache i Hurtownie Analityczne)

Baza wiedzy z zakresu przechowywania danych — atomowe notatki per silnik i mechanizm, indywidualne zadania praktyczne oraz interaktywne quizy.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Temat | Plik | Zakres |
| :--- | :--- | :--- |
| **PostgreSQL: Indeksy i EXPLAIN** | [`postgresql-indexes-and-explain.md`](notes/postgresql-indexes-and-explain.md) | B-Tree, indeks złożony, Partial/Covering Index, czytanie `EXPLAIN ANALYZE` |
| **PostgreSQL: Transakcje i Locking** | [`postgresql-transactions-and-locking.md`](notes/postgresql-transactions-and-locking.md) | ACID, WAL, MVCC, poziomy izolacji, Optimistic vs Pessimistic locking |
| **JPA / Hibernate pod spodem** | [`jpa-hibernate-internals.md`](notes/jpa-hibernate-internals.md) | `PersistenceContext`, dirty checking, problem N+1, pułapka `JOIN FETCH` + `Pageable` |
| **Twierdzenie CAP i PACELC** | [`cap-and-pacelc-theorem.md`](notes/cap-and-pacelc-theorem.md) | CP vs AP, latencja vs spójność w bazach rozproszonych |
| **MongoDB (Dokumentowa)** | [`mongodb-document-db.md`](notes/mongodb-document-db.md) | BSON, Embedding vs Referencing, limit 16 MB, kiedy wybierać |
| **Apache Cassandra** | [`apache-cassandra.md`](notes/apache-cassandra.md) | Masterless ring, SSTables, Partition vs Clustering Key, `QUORUM` |
| **Redis (In-Memory)** | [`redis-in-memory.md`](notes/redis-in-memory.md) | Struktury (`ZSET`), Cache-Aside, Cache Stampede/Penetration, Eviction |
| **Chmurowe NoSQL** | [`cloud-nosql-cosmosdb-and-dynamodb.md`](notes/cloud-nosql-cosmosdb-and-dynamodb.md) | Azure Cosmos DB (RU/s, spójność), GCP Firestore/Bigtable, AWS DynamoDB |
| **BigQuery, OLTP vs OLAP** | [`bigquery-and-olap.md`](notes/bigquery-and-olap.md) | Składowanie kolumnowe, Partitioning/Clustering, unikanie `SELECT *`, macierz wyboru |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`01-postgres-indexes-and-explain.md`](exercises/01-postgres-indexes-and-explain.md)
* [`02-jpa-n-plus-one-repro-and-fix.md`](exercises/02-jpa-n-plus-one-repro-and-fix.md)
* [`03-cassandra-and-mongo-data-modeling.md`](exercises/03-cassandra-and-mongo-data-modeling.md)
* [`04-redis-cache-aside-service.md`](exercises/04-redis-cache-aside-service.md)

### Quizy interaktywne (`quizzes/`)
* [`quiz-sql-postgres-jpa.md`](quizzes/quiz-sql-postgres-jpa.md)
* [`quiz-nosql-redis-bigquery.md`](quizzes/quiz-nosql-redis-bigquery.md)
