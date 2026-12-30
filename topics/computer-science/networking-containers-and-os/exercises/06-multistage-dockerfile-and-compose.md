# Zadanie 06: Multi-stage `Dockerfile` dla JVM + `docker-compose.yml`

**Dziedzina:** Docker i Konteneryzacja  
**Język:** Java 21 lub Kotlin

---

## Wymagania
1. Napisz dwuetapowy `Dockerfile` dla prostego serwisu Spring Boot / Ktor:
   * **Etap 1 (`builder`):** obraz JDK + Gradle/Maven; najpierw kopiuj pliki budowania i pobierz zależności (cache warstw!), dopiero potem kopiuj `src/`.
   * **Etap 2 (`runtime`):** lekki obraz JRE (np. `eclipse-temurin:21-jre`), utwórz nieuprzywilejowanego użytkownika (`USER appuser`), ustaw `JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=75.0`.
2. Napisz `docker-compose.yml` łączący serwis, `postgres:16` (z `volume` i `healthcheck`) oraz `redis:7`, tak aby aplikacja łączyła się z bazą po nazwie hosta `postgres`.
3. Porównaj rozmiar obrazu jednoetapowego vs dwuetapowego komendą `docker images`.
