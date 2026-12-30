---
title: Projektowanie REST API — OpenAPI, Wersjonowanie, Paginacja Kursorowa i ProblemDetail
topic: computer-science
tags:
  - rest
  - api-design
  - openapi
  - pagination
updated: 2026-12-30
---

# Projektowanie REST API (Best Practices na rozmowy)

---

## 1. Dobre praktyki projektowania endpointów

* **Rzeczowniki zamiast czasowników:** `POST /orders`, `GET /orders/{id}`, `DELETE /orders/{id}` lub `POST /orders/{id}/cancellations` (zamiast `/createOrder`, `/getOrderById`; dla jawnych akcji zmiany stanu spotyka się pragmatyczny wyjątek w stylu `POST /orders/{id}/cancel`).
* **Wersjonowanie API:** najczęściej w ścieżce (`/api/v1/orders`) — proste i widoczne w logach/routingu — lub w nagłówku `Accept`. Unikaj łamania kompatybilności wstecznej (dodawanie opcjonalnych pól w JSON jest bezpieczne; zmiana nazwy pola lub typu już nie).
* **OpenAPI / Swagger (Code-first vs Contract-first):**
  * *Code-first* (Springdoc): adnotacje w kodzie generują specyfikację YAML.
  * *Contract-first* (OpenAPI Generator): najpierw ustalacie kontrakt `openapi.yaml` między backendem i frontendem, a Gradle generuje interfejsy kontrolerów i DTO — bardzo popularne w większych projektach Java/Kotlin!
* **Jednolity format błędów — `ProblemDetail` (RFC 9457 — następca RFC 7807 / Spring 6+):** zamiast wymyślać własny JSON dla błędów, zwracaj standardowe pola `type`, `title`, `status`, `detail`, `instance` przez `@RestControllerAdvice`.

---

## 2. Paginacja: `Offset` vs `Cursor (Keyset)` — częste pytanie!

| Podejście | Jak działa? | Zalety | Wady |
| :--- | :--- | :--- | :--- |
| **Offset (`?page=5000&size=20`)** | `LIMIT 20 OFFSET 100000` | Proste skakanie na dowolną stronę `nr 50` | Dla dużych offsetów SQL i tak musi przeskanować i wyrzucić pierwsze 100k wierszy ($O(N)$); przy dopisywaniu nowych rekordów elementy się dublują/gubią między stronami! |
| **Cursor / Keyset (`?afterCreatedAt=...&afterId=...&size=20`)** | `WHERE (created_at, id) < (?, ?) ORDER BY created_at DESC, id DESC LIMIT 20` | Stała szybkość $O(\log n)$ z indeksu nawet na milionowym rekordzie; brak duplikatów przy nowym ruchu | Brak możliwości skoku wprost na „stronę 437” (świetne do *infinite scroll*, feedów, historii transakcji) |
