# Roadmapa: Bazy Danych

**Cel:** Opanować zarówno optymalizację PostgreSQL i pułapki JPA, jak i architekturę oraz modelowanie danych w MongoDB, Cassandrze, Redisie i Google BigQuery.

**Status ogólny:** `0 / 3 etapów ukończonych`

---

## Etap 1: PostgreSQL i JPA/Hibernate (Miesiąc 2–3)
- [ ] Przeczytać: [01 Indeksy i EXPLAIN](notes/01-postgresql-indexes-and-explain.md), [02 Transakcje i Locking](notes/02-postgresql-transactions-and-locking.md), [03 JPA pod spodem](notes/03-jpa-hibernate-internals.md).
- [ ] Wykonać: [01 Indeksy w Postgresie](exercises/01-postgres-indexes-and-explain.md) oraz [03 Reprodukcja N+1 w JPA](exercises/03-jpa-n-plus-one-repro-and-fix.md).
- [ ] Zaliczyć w czacie Antigravity: [`01-03-quiz-sql-postgres-jpa.md`](quizzes/01-03-quiz-sql-postgres-jpa.md).

## Etap 2: CAP, Redis, MongoDB, Cassandra i Chmurowe NoSQL (Miesiąc 3)
- [ ] Przeczytać: [04 CAP i PACELC](notes/04-cap-and-pacelc-theorem.md), [05 Redis](notes/05-redis-in-memory.md), [06 MongoDB](notes/06-mongodb-document-db.md), [07 Apache Cassandra](notes/07-apache-cassandra.md), [08 Chmurowe NoSQL: Cosmos DB / Firestore / DynamoDB](notes/08-cloud-nosql-cosmosdb-and-dynamodb.md).
- [ ] Wykonać: [05 Cache-Aside z Redisem](exercises/05-redis-cache-aside-service.md) oraz [06-07 Modelowanie Cassandra/MongoDB](exercises/06-07-cassandra-and-mongo-data-modeling.md).

## Etap 3: BigQuery, OLAP i wybór bazy (Miesiąc 3)
- [ ] Przeczytać: [09 BigQuery, OLTP vs OLAP i macierz wyboru](notes/09-bigquery-and-olap.md).
- [ ] Zaliczyć w czacie Antigravity: [`04-09-quiz-nosql-redis-bigquery.md`](quizzes/04-09-quiz-nosql-redis-bigquery.md).
