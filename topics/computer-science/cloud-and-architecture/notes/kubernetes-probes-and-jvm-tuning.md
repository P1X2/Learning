---
title: Kubernetes — Probes (Startup/Readiness/Liveness), Graceful Shutdown i pamięć JVM
topic: computer-science
tags:
  - kubernetes
  - jvm
  - spring-boot
  - troubleshooting
updated: 2026-12-30
---

# Kubernetes: Probes, Graceful Shutdown i Tuning JVM

---

## 1. Startup vs Readiness vs Liveness Probe

| Probe | Pytanie | Reakcja K8s przy błędzie | Pułapka |
| :--- | :--- | :--- | :--- |
| **Startup** | Czy aplikacja JVM już wstała? | Wstrzymuje Liveness/Readiness do pierwszego sukcesu | Chroni wolno startujący Spring Boot przed zabiciem na starcie |
| **Readiness** | Czy pod może przyjmować ruch HTTP? (`/actuator/health/readiness`) | **Wypina pod z `Service`**, ale **nie** restartuje kontenera | Tutaj warto sprawdzać gotowość krytycznych zależności |
| **Liveness** | Czy proces żyje i nie wisi w deadlocku? (`/actuator/health/liveness`) | **Zabija i restartuje kontener!** | **NIGDY** nie podpinaj tu bazy danych ani zewnętrznych API — chwilowa awaria bazy zrestartuje wszystkie pody naraz! |

---

## 2. Graceful Shutdown (`SIGTERM`)

Przy wdrożeniu lub skalowaniu w dół K8s wysyła **`SIGTERM`** i równolegle usuwa pod z Load Balancera. W Spring Boocie ustawiasz:
* `server.shutdown=graceful`
* `spring.lifecycle.timeout-per-shutdown-phase=30s`
* W YAML K8s `terminationGracePeriodSeconds` musi być większe niż powyższy timeout (np. `45s`), zanim K8s wyśle twarde `SIGKILL`.

---

## 3. Troubleshooting: `CrashLoopBackOff` i `OOMKilled`

* **`CrashLoopBackOff`:** aplikacja pada zaraz po starcie (zły config, błąd migracji Flyway). Diagnoza: `kubectl logs <pod> --previous` oraz `kubectl describe pod <pod>`.
* **`OOMKilled` (Exit Code 137):** kontener przekroczył `limits.memory`. Pamiętaj, że JVM zajmuje też pamięć **poza Heapem** (Metaspace, stosy wątków, Code Cache, Direct Buffers). Dlatego zamiast ręcznego `-Xmx` równego limitowi kontenera używaj **`-XX:MaxRAMPercentage=75.0`**!
