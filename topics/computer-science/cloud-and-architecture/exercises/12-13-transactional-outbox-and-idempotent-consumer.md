# Zadanie 12-13: Transactional Outbox + Idempotentny Konsument

**Dziedzina:** Chmura i Event-Driven (Kafka + PostgreSQL)  
**Język:** Java 21 lub Kotlin

---

## Treść
Zbuduj aplikację Spring Boot używającą PostgreSQL i Apache Kafka (Testcontainers lub Docker Compose) realizującą bezpieczne publikowanie i konsumpcję zdarzeń.

## Wymagania
1. **OrderService:** w jednej transakcji `@Transactional` zapisuje `Order` do tabeli `orders` oraz `OutboxEvent` do tabeli `outbox_events`.
2. **OutboxPublisher (`@Scheduled`):** co 1 s pobiera nieopublikowane rekordy (`SELECT ... FOR UPDATE SKIP LOCKED`), wysyła na topik `orders.created` z kluczem `orderId` i oznacza jako opublikowane.
3. **NotificationConsumer (`@KafkaListener`):** w jednej lokalnej transakcji DB atomowo zapisuje `eventId` w tabeli `processed_events` (`PRIMARY KEY (event_id)`) oraz rekord powiadomienia do tabeli `notifications` (a dopiero po zatwierdzeniu lub z osobnego outboxa wysyła zewnętrzny mail/HTTP — bo zewnętrzny call nie uczestniczy w transakcji Postgresa!). Przetestuj dwukrotne dostarczenie tego samego zdarzenia i udowodnij, że rekord/efekt powstał dokładnie raz.
