# Chmura, Messaging, Terraform i Kubernetes

Baza wiedzy z rozwiązań chmurowych (**GCP i Azure** jako główny fokus + wzmianka o **AWS**), **Terraforma (IaC)**, **CI/CD**, systemów messagingowych (**Apache Kafka, RabbitMQ, Redis Pub/Sub & Streams, GCP Pub/Sub, Azure Service Bus & Event Hubs**), **Kubernetesa** i **Obserwowalności**.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Obszar | Temat | Plik | Zakres |
| :--- | :--- | :--- | :--- |
| **Chmura** | **Google Cloud (GCP)** | [`gcp-services-for-backend.md`](notes/gcp-services-for-backend.md) | Cloud Run, GKE, Cloud SQL, BigQuery, GCS, Pub/Sub, Workload Identity, VPC |
| **Chmura** | **Microsoft Azure** | [`azure-services-for-backend.md`](notes/azure-services-for-backend.md) | AKS, Container Apps, Azure SQL, Cosmos DB, Service Bus, Event Hubs, Key Vault |
| **Chmura** | **GCP vs Azure vs AWS** | [`cloud-comparison-gcp-azure-aws.md`](notes/cloud-comparison-gcp-azure-aws.md) | Mapa odpowiedników usług między trzema głównymi chmurami |
| **IaC & CI/CD** | **Terraform (IaC)** | [`terraform-iac-basics.md`](notes/terraform-iac-basics.md) | HCL (`provider`, `resource`, `module`), State & Locking, `plan`/`apply`, drift |
| **IaC & CI/CD** | **CI/CD Pipelines** | [`ci-cd-pipelines-basics.md`](notes/ci-cd-pipelines-basics.md) | Etapy pipeline'u Java/Kotlin, Rolling / Blue-Green / Canary, Expand-and-Contract |
| **Messaging** | **Kafka: Podstawy** | [`apache-kafka-fundamentals.md`](notes/apache-kafka-fundamentals.md) | Topic, partycja, Message Key, offset, Consumer Group, rebalancing |
| **Messaging** | **Kafka: Outbox i Niezawodność** | [`kafka-reliability-and-outbox.md`](notes/kafka-reliability-and-outbox.md) | At-least-once, idempotentność, **Transactional Outbox**, CDC Debezium, DLQ, Saga |
| **Messaging** | **RabbitMQ (AMQP)** | [`rabbitmq-fundamentals.md`](notes/rabbitmq-fundamentals.md) | Exchange (Direct/Fanout/Topic), Bindings, ACK, Prefetch, DLX/DLQ, Rabbit vs Kafka |
| **Messaging** | **Redis Messaging** | [`redis-messaging-pubsub-and-streams.md`](notes/redis-messaging-pubsub-and-streams.md) | Redis Pub/Sub (brak trwałości!) vs Redis Streams (`XADD`, Consumer Groups, `XACK`) |
| **Messaging** | **Cloud Messaging** | [`cloud-messaging-pubsub-and-service-bus.md`](notes/cloud-messaging-pubsub-and-service-bus.md) | GCP Pub/Sub (Push/Pull), Azure Service Bus vs Event Hubs, AWS SQS/SNS |
| **Orkiestracja** | **Kubernetes: Podstawy** | [`kubernetes-fundamentals.md`](notes/kubernetes-fundamentals.md) | Pod, Deployment, Service, Ingress, ConfigMap/Secret |
| **Orkiestracja** | **Kubernetes: Probes i JVM** | [`kubernetes-probes-and-jvm-tuning.md`](notes/kubernetes-probes-and-jvm-tuning.md) | Startup/Readiness/Liveness, Graceful Shutdown (`SIGTERM`), `OOMKilled` w JVM |
| **Monitoring** | **Obserwowalność** | [`observability-logs-metrics-tracing.md`](notes/observability-logs-metrics-tracing.md) | Logi JSON, RED metrics (`p95`/`p99`), OpenTelemetry Distributed Tracing |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`01-transactional-outbox-and-idempotent-consumer.md`](exercises/01-transactional-outbox-and-idempotent-consumer.md)
* [`02-kubernetes-spring-boot-manifests.md`](exercises/02-kubernetes-spring-boot-manifests.md)
* [`03-cloud-pdf-pipeline-design.md`](exercises/03-cloud-pdf-pipeline-design.md)
* [`04-rabbitmq-routing-and-dlq.md`](exercises/04-rabbitmq-routing-and-dlq.md)
* [`05-terraform-gcp-or-azure-starter.md`](exercises/05-terraform-gcp-or-azure-starter.md)

### Quizy interaktywne (`quizzes/`)
* [`quiz-kafka-and-event-driven.md`](quizzes/quiz-kafka-and-event-driven.md)
* [`quiz-messaging-rabbit-redis-pubsub.md`](quizzes/quiz-messaging-rabbit-redis-pubsub.md)
* [`quiz-cloud-and-kubernetes.md`](quizzes/quiz-cloud-and-kubernetes.md)
