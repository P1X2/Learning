---
title: Twierdzenie CAP i PACELC w bazach rozproszonych
topic: computer-science
tags:
  - distributed-systems
  - cap-theorem
  - pacelc
  - databases
updated: 2026-12-30
---

# Twierdzenie CAP i PACELC

---

## 1. Twierdzenie CAP (Brewer)

W rozproszonym systemie danych mamy trzy własności:
* **C (Consistency — Linearizability):** każdy odczyt zwraca wynik ostatniego zatwierdzonego zapisu (wszystkie węzły widzą te same dane w tym samym momencie).
* **A (Availability):** każde żądanie do działającego węzła otrzymuje odpowiedź (bez błędu), nawet jeśli dane są lekko nieświeże.
* **P (Partition Tolerance):** system działa dalej mimo przerwania lub opóźnienia komunikacji sieciowej między węzłami.

**Kluczowy wniosek:** w prawdziwej sieci **podziały sieci (P) zawsze mogą wystąpić**, więc nie wybierasz „CA” — wybierasz w chwili awarii sieci między:
* **CP** (np. system bankowy, ZooKeeper, pojedynczy leader z synchronicznym quorum) — woli zwrócić błąd/odrzucić zapis niż pozwolić na rozjazd danych.
* **AP** (np. Cassandra w domyślnej konfiguracji, koszyk zakupowy) — przyjmuje zapisy/odczyty mimo rozłączenia węzłów, a spójność wyrównuje później (*Eventual Consistency*).

---

## 2. PACELC (ważne rozszerzenie!)

Twierdzenie CAP mówi tylko o momencie *awarii sieci (P)*. **PACELC** dopowiada, co dzieje się **na co dzień, gdy sieć działa normalnie (Else)**:
* **Jeśli P (Partition):** wybierasz między **A** a **C**.
* **W przeciwnym razie (E — Else):** wybierasz między **L (Latency — niskim opóźnieniem)** a **C (Consistency — spójnością replik)**!

Przykłady:
* **Apache Cassandra:** **PA / EL** — stawia na dostępność przy awarii i niskie opóźnienia na co dzień (ale pozwala wymusić `QUORUM` tam, gdzie trzeba).
* **PostgreSQL (z synchroniczną repliką) / Spanner:** **PC / EC** — zawsze priorytetem jest spójność danych kosztem wyższej latencji przy zapisie.
