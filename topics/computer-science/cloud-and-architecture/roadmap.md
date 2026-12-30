# Roadmapa: Chmura, Messaging, Terraform i Kubernetes

**Cel:** Opanować chmury **GCP i Azure** (+ porównanie z AWS), **Terraforma** i **CI/CD**, wszystkie główne systemy **messagingu** (Kafka, RabbitMQ, Redis Streams, Pub/Sub, Service Bus/Event Hubs) oraz życie aplikacji JVM na **Kubernetesie**.

**Status ogólny:** `0 / 4 etapów ukończonych`

---

## Etap 1: Chmura (GCP, Azure, AWS), Terraform i CI/CD (Miesiąc 4)
- [ ] Przeczytać: [01 GCP](notes/01-gcp-services-for-backend.md), [02 Azure](notes/02-azure-services-for-backend.md), [03 Porównanie GCP/Azure/AWS](notes/03-cloud-comparison-gcp-azure-aws.md).
- [ ] Przeczytać: [04 Podstawy Terraforma](notes/04-terraform-iac-basics.md) oraz [05 CI/CD Pipelines](notes/05-ci-cd-pipelines-basics.md).
- [ ] Wykonać: [01-03 Projekt PDF Pipeline](exercises/01-03-cloud-pdf-pipeline-design.md) oraz [04 Terraform Starter](exercises/04-terraform-gcp-or-azure-starter.md).

## Etap 2: Kubernetes i Obserwowalność (Miesiąc 4)
- [ ] Przeczytać: [06 Kubernetes: Podstawy](notes/06-kubernetes-fundamentals.md), [07 Probes i JVM Tuning](notes/07-kubernetes-probes-and-jvm-tuning.md), [08 Obserwowalność](notes/08-observability-logs-metrics-tracing.md).
- [ ] Wykonać: [06-07 Manifesty Kubernetes](exercises/06-07-kubernetes-spring-boot-manifests.md).
- [ ] Zaliczyć quiz: [`01-08-quiz-cloud-and-kubernetes.md`](quizzes/01-08-quiz-cloud-and-kubernetes.md).

## Etap 3: RabbitMQ, Redis Messaging i Cloud Pub/Sub / Service Bus (Miesiąc 4)
- [ ] Przeczytać: [09 RabbitMQ](notes/09-rabbitmq-fundamentals.md), [10 Redis Pub/Sub vs Streams](notes/10-redis-messaging-pubsub-and-streams.md), [11 Cloud Messaging](notes/11-cloud-messaging-pubsub-and-service-bus.md).
- [ ] Wykonać: [09 RabbitMQ Routing i DLQ](exercises/09-rabbitmq-routing-and-dlq.md).
- [ ] Zaliczyć quiz: [`09-11-quiz-messaging-rabbit-redis-pubsub.md`](quizzes/09-11-quiz-messaging-rabbit-redis-pubsub.md).

## Etap 4: Apache Kafka (Miesiąc 4)
- [ ] Przeczytać: [12 Kafka: Podstawy](notes/12-apache-kafka-fundamentals.md) oraz [13 Kafka: Outbox i Niezawodność](notes/13-kafka-reliability-and-outbox.md).
- [ ] Wykonać: [12-13 Transactional Outbox + Idempotentny Konsument](exercises/12-13-transactional-outbox-and-idempotent-consumer.md).
- [ ] Zaliczyć quiz: [`12-13-quiz-kafka-and-event-driven.md`](quizzes/12-13-quiz-kafka-and-event-driven.md).
