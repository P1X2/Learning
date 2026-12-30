# Roadmapa: Chmura, Messaging, Terraform i Kubernetes

**Cel:** Opanować chmury **GCP i Azure** (+ porównanie z AWS), **Terraforma** i **CI/CD**, wszystkie główne systemy **messagingu** (Kafka, RabbitMQ, Redis Streams, Pub/Sub, Service Bus/Event Hubs) oraz życie aplikacji JVM na **Kubernetesie**.

**Status ogólny:** `0 / 4 etapów ukończonych`

---

## Etap 1: Chmura (GCP, Azure, AWS), Terraform i CI/CD (Miesiąc 4)
- [ ] Przeczytać: [GCP](notes/gcp-services-for-backend.md), [Azure](notes/azure-services-for-backend.md), [Porównanie GCP/Azure/AWS](notes/cloud-comparison-gcp-azure-aws.md).
- [ ] Przeczytać: [Podstawy Terraforma](notes/terraform-iac-basics.md) oraz [CI/CD Pipelines](notes/ci-cd-pipelines-basics.md).
- [ ] Wykonać: [03 Projekt PDF Pipeline](exercises/03-cloud-pdf-pipeline-design.md) oraz [05 Terraform Starter](exercises/05-terraform-gcp-or-azure-starter.md).

## Etap 2: Apache Kafka (Miesiąc 4)
- [ ] Przeczytać: [Kafka: Podstawy](notes/apache-kafka-fundamentals.md) oraz [Kafka: Outbox i Niezawodność](notes/kafka-reliability-and-outbox.md).
- [ ] Wykonać: [01 Transactional Outbox + Idempotentny Konsument](exercises/01-transactional-outbox-and-idempotent-consumer.md).
- [ ] Zaliczyć quiz: [`quiz-kafka-and-event-driven.md`](quizzes/quiz-kafka-and-event-driven.md).

## Etap 3: RabbitMQ, Redis Messaging i Cloud Pub/Sub / Service Bus (Miesiąc 4)
- [ ] Przeczytać: [RabbitMQ](notes/rabbitmq-fundamentals.md), [Redis Pub/Sub vs Streams](notes/redis-messaging-pubsub-and-streams.md), [Cloud Messaging](notes/cloud-messaging-pubsub-and-service-bus.md).
- [ ] Wykonać: [04 RabbitMQ Routing i DLQ](exercises/04-rabbitmq-routing-and-dlq.md).
- [ ] Zaliczyć quiz: [`quiz-messaging-rabbit-redis-pubsub.md`](quizzes/quiz-messaging-rabbit-redis-pubsub.md).

## Etap 4: Kubernetes i Obserwowalność (Miesiąc 4)
- [ ] Przeczytać: [Kubernetes: Podstawy](notes/kubernetes-fundamentals.md), [Probes i JVM Tuning](notes/kubernetes-probes-and-jvm-tuning.md), [Obserwowalność](notes/observability-logs-metrics-tracing.md).
- [ ] Wykonać: [02 Manifesty Kubernetes](exercises/02-kubernetes-spring-boot-manifests.md).
- [ ] Zaliczyć quiz: [`quiz-cloud-and-kubernetes.md`](quizzes/quiz-cloud-and-kubernetes.md).
