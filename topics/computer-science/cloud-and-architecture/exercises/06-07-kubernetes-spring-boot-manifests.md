# Zadanie 06-07: Produkcyjne manifesty Kubernetes dla Spring Boot

**Dziedzina:** Kubernetes & JVM

---

## Treść
Napisz kompletne manifesty `deployment.yaml` oraz `service.yaml` dla mikroserwisu `orders-service` (port `8080`).

## Wymagania
1. `replicas: 3`, strategia `RollingUpdate` (`maxUnavailable: 0`, `maxSurge: 1`).
2. `resources`: `requests` i `limits` dla CPU oraz Memory (`limits.memory: 1Gi`) + zmienna `JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=75.0`.
3. Osobne `startupProbe`, `readinessProbe` (`/actuator/health/readiness`) i `livenessProbe` (`/actuator/health/liveness`).
4. `terminationGracePeriodSeconds: 45` dopasowane do `server.shutdown=graceful`.
5. Hasło do bazy wstrzyknięte z `Secret`, a adres URL bazy z `ConfigMap`.
