---
title: Docker, Kontenery vs Maszyny Wirtualne (VM) i Multi-stage Builds JVM
topic: computer-science
tags:
  - docker
  - containers
  - virtual-machines
  - jvm
updated: 2026-12-30
---

# Docker: Kontenery vs Maszyny Wirtualne (VM)

---

## 1. Maszyna Wirtualna (VM) vs Kontener

* **Maszyna Wirtualna (VM):** działa na **Hypervisorze** i uruchamia **cały system operacyjny z własnym jądrem (Guest OS)** — duży rozmiar (GB), długi start (dziesiątki sekund), wysoki narzut RAM/CPU, ale bardzo silna izolacja sprzętowa.
* **Kontener (Docker):** **współdzieli jądro systemu gospodarza (Host OS Linux)**. Z punktu widzenia Linuxa to po prostu **odizolowany proces** wykorzystujący dwa mechanizmy kernela:
  1. **`namespaces`** — izolują to, co proces **widzi** (własne drzewo procesów PID, interfejsy sieciowe, system plików).
  2. **`cgroups` (Control Groups)** — ograniczają zasoby, jakie proces **może zużyć** (limity CPU i RAM).
  *(Na macOS Docker Desktop uruchamia pod spodem lekką linuksową VM, żeby dostarczyć jądro Linuxa).*

---

## 2. Docker dla aplikacji Java / Kotlin

* **Obraz (Image) vs Kontener (Container):** obraz to niemutowalny szablon warstw tylko do odczytu; kontener to uruchomiona instancja z cienką warstwą zapisu.
* **Cache warstw w `Dockerfile`:** najpierw kopiuj `build.gradle.kts` / `pom.xml` i pobierz zależności, a dopiero potem kopiuj `src/` — zmiana w kodzie nie pobiera internetu przy każdym `docker build`.
* **Multi-stage Build:**
  1. Etap `build` (obraz z JDK + Gradle) kompiluje `app.jar`.
  2. Etap `runtime` (lekki obraz wyłącznie z **JRE**, np. `eclipse-temurin:21-jre` + użytkownik nie-root + `-XX:MaxRAMPercentage=75.0`) kopiuje tylko `app.jar` — redukcja obrazu z ~800 MB do ~200 MB!
* **Sieć w Docker Compose:** kontenery w jednej sieci `bridge` łączą się ze sobą po **nazwie serwisu** (np. `postgres:5432`), a **nie** `localhost`!
