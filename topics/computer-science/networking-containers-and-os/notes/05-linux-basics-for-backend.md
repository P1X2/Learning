---
title: Podstawy Linuxa dla backendowca (procesy, porty, sygnały, deskryptory)
topic: computer-science
tags:
  - linux
  - os
  - troubleshooting
updated: 2026-12-30
---

# Podstawy Linuxa dla Backendowca

Zestaw komend i pojęć systemowych przydatnych przy debugowaniu kontenerów, serwerów i rozmowach produkcyjnych.

---

## 1. Podstawowa diagnostyka w terminalu

| Cel | Komenda | Po co? |
| :--- | :--- | :--- |
| Procesy i CPU/RAM | `ps aux`, `top` / `htop`, `free -h` | Sprawdzić, czy proces JVM żyje i ile zjada pamięci |
| Miejsce na dysku | `df -h` | Pełny dysk od logów potrafi zablokować zapisy bazy lub start aplikacji! |
| Zajęte porty i gniazda | `ss -tulpn` (lub `lsof -i :8080`) | Diagnoza błędu `Port 8080 was already in use` |
| Podgląd DNS i HTTP/TLS | `dig domena.pl`, `curl -v https://...` | Sprawdzenie czy problem leży w DNS, certyfikacie TLS czy odpowiedzi HTTP |

---

## 2. Sygnały systemowe i Deskryptory plików

* **`SIGTERM` (15):** uprzejmy sygnał zakończenia — Spring Boot przechwytuje go i uruchamia **Graceful Shutdown** (dokańcza aktywne żądania).
* **`SIGKILL` (9):** natychmiastowe zabicie procesu przez jądro bez możliwości posprzątania (tak samo działa `OOMKilled`).
* **Deskryptory plików (`ulimit -n`):** w systemach Unix/Linux gniazda sieciowe TCP, pliki i potoki są reprezentowane jako deskryptory plików (*file descriptors*). Zbyt niski limit systemu pod dużym ruchem powoduje błąd `Too many open files`.
