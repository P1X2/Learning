# Chmura, Messaging, Terraform i Kubernetes

Baza wiedzy z rozwiązań chmurowych (**GCP i Azure** jako główny fokus + wzmianka o **AWS**), **Terraforma (IaC)**, **CI/CD**, systemów messagingowych (**Apache Kafka, RabbitMQ, Redis Pub/Sub & Streams, GCP Pub/Sub, Azure Service Bus & Event Hubs**), **Kubernetesa** i **Obserwowalności**.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Obszar | Temat | Plik | Zakres |
| :--- | :--- | :--- | :--- |
| **Chmura** | **Google Cloud (GCP)** | [`01-gcp-services-for-backend.md`](notes/01-gcp-services-for-backend.md) | Cloud Run, GKE, Cloud SQL, BigQuery, GCS, Pub/Sub, Workload Identity, VPC |
| **Chmura** | **Microsoft Azure** | [`02-azure-services-for-backend.md`](notes/02-azure-services-for-backend.md) | AKS, Container Apps, Azure SQL, Cosmos DB, Service Bus, Event Hubs, Key Vault |
| **Chmura** | **GCP vs Azure vs AWS** | [`03-cloud-comparison-gcp-azure-aws.md`](notes/03-cloud-comparison-gcp-azure-aws.md) | Mapa odpowiedników usług między trzema głównymi chmurami |
| **IaC & CI/CD** | **Terraform (IaC)** | [`04-terraform-iac-basics.md`](notes/04-terraform-iac-basics.md) | HCL (`provider`, `resource`, `module`), State & Locking, `plan`/`apply`, drift |
| **IaC & CI/CD** | **CI/CD Pipelines** | [`05-ci-cd-pipelines-basics.md`](notes/05-ci-cd-pipelines-basics.md) | Etapy pipeline'u Java/Kotlin, Rolling / Blue-Green / Canary, Expand-and-Contract |
| **Orkiestracja** | **Kubernetes: Podstawy** | [`06-kubernetes-fundamentals.md`](notes/06-kubernetes-fundamentals.md) | Pod, Deployment, Service, Ingress, ConfigMap/Secret |
| **Orkiestracja** | **Kubernetes: Probes i JVM** | [`07-kubernetes-probes-and-jvm-tuning.md`](notes/07-kubernetes-probes-and-jvm-tuning.md) | Startup/Readiness/Liveness, Graceful Shutdown (`SIGTERM`), `OOMKilled` w JVM |
| **Monitoring** | **Obserwowalność** | [`08-observability-logs-metrics-tracing.md`](notes/08-observability-logs-metrics-tracing.md) | Logi JSON, RED metrics (`p95`/`p99`), OpenTelemetry Distributed Tracing |
| **Messaging** | **RabbitMQ (AMQP)** | [`09-rabbitmq-fundamentals.md`](notes/09-rabbitmq-fundamentals.md) | Exchange (Direct/Fanout/Topic), Bindings, ACK, Prefetch, DLX/DLQ, Rabbit vs Kafka |
| **Messaging** | **Redis Messaging** | [`10-redis-messaging-pubsub-and-streams.md`](notes/10-redis-messaging-pubsub-and-streams.md) | Redis Pub/Sub (brak trwałości!) vs Redis Streams (`XADD`, Consumer Groups, `XACK`) |
| **Messaging** | **Cloud Messaging** | [`11-cloud-messaging-pubsub-and-service-bus.md`](notes/11-cloud-messaging-pubsub-and-service-bus.md) | GCP Pub/Sub (Push/Pull), Azure Service Bus vs Event Hubs, AWS SQS/SNS |
| **Messaging** | **Kafka: Podstawy** | [`12-apache-kafka-fundamentals.md`](notes/12-apache-kafka-fundamentals.md) | Topic, partycja, Message Key, offset, Consumer Group, rebalancing |
| **Messaging** | **Kafka: Outbox i Niezawodność** | [`13-kafka-reliability-and-outbox.md`](notes/13-kafka-reliability-and-outbox.md) | At-least-once, idempotentność, **Transactional Outbox**, CDC Debezium, DLQ, Saga |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`01-03-cloud-pdf-pipeline-design.md`](exercises/01-03-cloud-pdf-pipeline-design.md)
* [`04-terraform-gcp-or-azure-starter.md`](exercises/04-terraform-gcp-or-azure-starter.md)
* [`06-07-kubernetes-spring-boot-manifests.md`](exercises/06-07-kubernetes-spring-boot-manifests.md)
* [`09-rabbitmq-routing-and-dlq.md`](exercises/09-rabbitmq-routing-and-dlq.md)
* [`12-13-transactional-outbox-and-idempotent-consumer.md`](exercises/12-13-transactional-outbox-and-idempotent-consumer.md)

### Quizy interaktywne (`quizzes/`)
* [`01-08-quiz-cloud-and-kubernetes.md`](quizzes/01-08-quiz-cloud-and-kubernetes.md)
* [`09-11-quiz-messaging-rabbit-redis-pubsub.md`](quizzes/09-11-quiz-messaging-rabbit-redis-pubsub.md)
* [`12-13-quiz-kafka-and-event-driven.md`](quizzes/12-13-quiz-kafka-and-event-driven.md)
