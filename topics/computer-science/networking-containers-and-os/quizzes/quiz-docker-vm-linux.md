---
title: Quiz interaktywny — Docker, Maszyny Wirtualne (VM) i Podstawy Linuxa
topic: computer-science
tags:
  - quiz
  - docker
  - vm
  - linux
updated: 2026-12-30
---

# Quiz: Docker, VM i Linux

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź użytkownika, oceń i uzupełnij braki.

---

## Bank pytań (6 pytań)

1. **[Docker vs VM]** Czym kontener Dockera różni się od maszyny wirtualnej (VM), i jakie dwa mechanizmy jądra Linuxa tworzą kontener?
   * *Kryteria:* VM ma własny Guest OS i kernel na hypervisorze; kontener współdzieli kernel Host OS i używa **`namespaces`** (izolacja widoczności) oraz **`cgroups`** (limity CPU/RAM).
2. **[Docker Compose `localhost`]** Aplikacja Spring Boot w kontenerze ma `jdbc:postgresql://localhost:5432/db` i dostaje `Connection refused`, choć kontener Postgresa działa obok w Compose. Dlaczego?
   * *Kryteria:* `localhost` wewnątrz kontenera to sam ten kontener (osobny network namespace); trzeba użyć nazwy serwisu z Compose, np. `postgres:5432`.
3. **[Multi-stage Build & Cache]** Dlaczego w `Dockerfile` dla Javy/Kotlina robimy Multi-stage build i kopiujemy `build.gradle.kts` przed `src/`?
   * *Kryteria:* multi-stage oddziela ciężki obraz `JDK + Gradle` od lekkiego `JRE` w runtime (mniejszy rozmiar, mniej podatności); kopiowanie definicji zależności przed `src/` wykorzystuje cache warstw Dockera.
4. **[Docker `0.0.0.0` vs `127.0.0.1`]** Jeśli serwer wewnątrz kontenera nasłuchuje na `127.0.0.1:8080`, dlaczego z zewnątrz (przez port mapping `-p 8080:8080`) nie da się do niego połączyć?
   * *Kryteria:* `127.0.0.1` przyjmuje ruch tylko z interfejsu loopback wewnątrz kontenera; serwer w kontenerze musi bindować się na `0.0.0.0`.
5. **[Sygnały Linuxa]** Jaka jest różnica między `SIGTERM` a `SIGKILL` przy zamykaniu kontenera?
   * *Kryteria:* `SIGTERM (15)` pozwala aplikacji wykonać *Graceful Shutdown*; `SIGKILL (9)` zabija proces natychmiast na poziomie jądra bez szansy na posprzątanie.
6. **[Diagnostyka Linux]** Jaką komendą sprawdzisz, jaki proces zajmuje port `8080`, a jaką sprawdzisz czy na serwerze nie skończyło się miejsce na dysku?
   * *Kryteria:* port: `ss -tulpn` / `lsof -i :8080`; dysk: `df -h`.
