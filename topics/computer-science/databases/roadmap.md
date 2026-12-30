# Roadmapa: Bazy Danych

**Cel:** Opanować zarówno optymalizację PostgreSQL i pułapki JPA, jak i architekturę oraz modelowanie danych w MongoDB, Cassandrze, Redisie i Google BigQuery.

**Status ogólny:** `0 / 3 etapów ukończonych`

---

## Etap 1: PostgreSQL i JPA/Hibernate (Miesiąc 2–3)
- [ ] Przeczytać: [Indeksy i EXPLAIN](notes/postgresql-indexes-and-explain.md), [Transakcje i Locking](notes/postgresql-transactions-and-locking.md), [JPA pod spodem](notes/jpa-hibernate-internals.md).
- [ ] Wykonać: [01 Indeksy w Postgresie](exercises/01-postgres-indexes-and-explain.md) oraz [02 Reprodukcja N+1 w JPA](exercises/02-jpa-n-plus-one-repro-and-fix.md).
- [ ] Zaliczyć w czacie Antigravity: [`quiz-sql-postgres-jpa.md`](quizzes/quiz-sql-postgres-jpa.md).

## Etap 2: CAP, MongoDB, Cassandra i Redis (Miesiąc 3)
- [ ] Przeczytać: [CAP i PACELC](notes/cap-and-pacelc-theorem.md), [MongoDB](notes/mongodb-document-db.md), [Apache Cassandra](notes/apache-cassandra.md), [Redis](notes/redis-in-memory.md), [Chmurowe NoSQL: Cosmos DB / Firestore / DynamoDB](notes/cloud-nosql-cosmosdb-and-dynamodb.md).
- [ ] Wykonać: [03 Modelowanie Cassandra/MongoDB](exercises/03-cassandra-and-mongo-data-modeling.md) oraz [04 Cache-Aside z Redisem](exercises/04-redis-cache-aside-service.md).

## Etap 3: BigQuery, OLAP i wybór bazy (Miesiąc 3)
- [ ] Przeczytać: [BigQuery, OLTP vs OLAP i macierz wyboru](notes/bigquery-and-olap.md).
- [ ] Zaliczyć w czacie Antigravity: [`quiz-nosql-redis-bigquery.md`](quizzes/quiz-nosql-redis-bigquery.md).
