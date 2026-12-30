# Chmura, Event-Driven i Kubernetes

Baza wiedzy z rozwiązań chmurowych (**AWS / GCP**), **Apache Kafka**, **Kubernetes** oraz **Obserwowalności**.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Temat | Plik | Zakres |
| :--- | :--- | :--- |
| **Mapa usług AWS vs GCP** | [`aws-vs-gcp-services-map.md`](notes/aws-vs-gcp-services-map.md) | Cloud Run/Fargate, S3/GCS, Pre-signed URL, IAM, VPC/NAT, Terraform |
| **Kafka: Podstawy** | [`apache-kafka-fundamentals.md`](notes/apache-kafka-fundamentals.md) | Topic, partycja, Message Key, offset, Consumer Group, rebalancing |
| **Kafka: Outbox i Niezawodność** | [`kafka-reliability-and-outbox.md`](notes/kafka-reliability-and-outbox.md) | At-least-once, idempotentność, **Transactional Outbox**, CDC Debezium, DLQ, Saga |
| **Kubernetes: Podstawy** | [`kubernetes-fundamentals.md`](notes/kubernetes-fundamentals.md) | Pod, Deployment, Service, Ingress, ConfigMap/Secret |
| **Kubernetes: Probes i JVM** | [`kubernetes-probes-and-jvm-tuning.md`](notes/kubernetes-probes-and-jvm-tuning.md) | Startup/Readiness/Liveness, Graceful Shutdown (`SIGTERM`), `OOMKilled` w JVM |
| **Obserwowalność** | [`observability-logs-metrics-tracing.md`](notes/observability-logs-metrics-tracing.md) | Logi JSON, RED metrics (`p95`/`p99`), OpenTelemetry Distributed Tracing |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`01-transactional-outbox-and-idempotent-consumer.md`](exercises/01-transactional-outbox-and-idempotent-consumer.md)
* [`02-kubernetes-spring-boot-manifests.md`](exercises/02-kubernetes-spring-boot-manifests.md)
* [`03-cloud-pdf-pipeline-design.md`](exercises/03-cloud-pdf-pipeline-design.md)

### Quizy interaktywne (`quizzes/`)
* [`quiz-kafka-and-event-driven.md`](quizzes/quiz-kafka-and-event-driven.md)
* [`quiz-cloud-and-kubernetes.md`](quizzes/quiz-cloud-and-kubernetes.md)
