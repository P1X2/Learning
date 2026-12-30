# Zadanie 09: RabbitMQ Routing (`TopicExchange`) i obsługa DLQ

**Dziedzina:** Messaging (RabbitMQ + Spring AMQP)  
**Język:** Java 21 lub Kotlin

---

## Treść
Zbuduj aplikację Spring Boot z `spring-boot-starter-amqp` i RabbitMQ w Dockerze/Testcontainers.

## Wymagania
1. Zadeklaruj `TopicExchange` (`orders.exchange`) oraz dwie kolejki:
   * `orders.eu.queue` zbindowaną wzorcem `order.eu.*`
   * `orders.audit.queue` zbindowaną wzorcem `order.#`
2. Podepnij do `orders.eu.queue` **Dead Letter Exchange (DLX)** i kolejkę `orders.eu.dlq`.
3. Napisz test integracyjny:
   * Wiadomość z routing key `order.eu.created` trafia do obu kolejek, a `order.us.created` tylko do `orders.audit.queue`.
   * Gdy konsument `orders.eu.queue` rzuci wyjątek biznesowy (lub wyśle `NACK` z `requeue = false`), wiadomość po próbach trafia na `orders.eu.dlq` zamiast zapętlać kolejkę.
