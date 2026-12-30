---
title: CI/CD Pipelines i strategie wdrożeń (Blue-Green, Canary, Rolling)
topic: computer-science
tags:
  - ci-cd
  - devops
  - deployment
updated: 2026-12-30
---

# CI/CD Pipelines i Strategie Wdrożeń

W ogłoszeniach prawie zawsze pojawia się **GitHub Actions**, **GitLab CI** lub **Azure DevOps Pipelines**. Backendowiec powinien rozumieć, jak wygląda bezpieczna ścieżka od `git push` do produkcji.

---

## 1. Typowy pipeline dla projektu Java / Kotlin + Spring Boot

1. **Build & Static Checks:** kompilacja (Gradle/Maven), lintery (`ktlint` / Spotless), skan podatności zależności.
2. **Unit & Slice Tests:** szybkie testy bez Dockera (sekundy).
3. **Integration Tests (Testcontainers):** odpalenie prawdziwego Postgresa/Kafki/Redisa w kontenerach na runnerze CI.
4. **Docker Build & Security Scan:** zbudowanie multi-stage obrazu, skanowanie CVE (np. Trivy), wypchnięcie otagowanego obrazu (np. SHA commita, **nigdy samo `:latest`!**) do Artifact Registry / ACR.
5. **Deploy & Smoke Check:** aktualizacja manifestu K8s (np. GitOps / ArgoCD / Helm) lub wdrożenie nowej rewizji Cloud Run + weryfikacja `readinessProbe`.

---

## 2. Strategie wdrożeń bez przestojów

* **Rolling Update (domyślna w K8s):** stopniowo podmienia stare pody nowymi — prosta i tania, ale przez chwilę działają dwie wersje aplikacji naraz (dlatego migracje bazy **Flyway muszą być wstecznie kompatybilne**, np. wzorzec *Expand-and-Contract*: najpierw dodaj nową kolumnę jako nullable, dopiero w kolejnym deployu usuń starą!).
* **Blue-Green:** utrzymujesz dwa pełne środowiska (`Blue` = stare, `Green` = nowe). Po przetestowaniu `Green` przełączasz cały ruch na Load Balancerze jednym ruchem (błyskawiczny rollback z powrotem na `Blue`, ale kosztuje podwójną infrastrukturę na czas deployu).
* **Canary Deployment:** puszczasz nową wersję najpierw dla np. **5% ruchu** użytkowników, obserwujesz metryki błędów `5xx` i latencję `p99`, i stopniowo zwiększasz do 100%.
