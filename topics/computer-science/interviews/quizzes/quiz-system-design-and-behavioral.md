---
title: Quiz interaktywny — System Design i Behavioral (Accenture / STAR)
topic: computer-science
tags:
  - quiz
  - system-design
  - behavioral
  - star
updated: 2026-12-30
---

# Quiz: System Design i Behavioral (STAR)

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj HTML (radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte po jednym (dla pytań behavioralnych proś o pełną strukturę STAR z mierzalnym rezultatem).

---

## Bank pytań (6 pytań)

1. **[System Design — Kolejność kroków]** Masz 45 minut na zaprojektowanie systemu powiadomień. Co robisz przez pierwsze 5 minut zanim narysujesz pierwszą skrzynkę na diagramie?
   * *Kryteria:* doprecyzowanie wymagań funkcjonalnych (co odcinamy) i niefunkcjonalnych (skala QPS, latencja, spójność), szybkie szacunki read/write-heavy.
2. **[System Design — Płatności]** Dlaczego przy endpointach płatności i rezerwacji samo `POST /pay` jest niebezpieczne i jak projektujesz ochronę przed podwójnym obciążeniem?
   * *Kryteria:* `Idempotency-Key` sprawdzany atomowo po stronie serwera, stanowa maszyna zleceń, Transactional Outbox dla zdarzeń.
3. **[System Design — Paginacja]** Dlaczego w News Feedzie lub historii milionów transakcji paginacja `LIMIT 20 OFFSET 100000` w SQL jest zła, i czym ją zastępujemy?
   * *Kryteria:* baza i tak musi przeskanować i odrzucić pierwsze 100 000 wierszy (wolne $O(N)$) + przesuwanie wyników przy nowych wpisach; zastępujemy **paginacją kursorową (keyset pagination)** po `(created_at, id)`.
4. **[System Design — Celebrity Problem]** W systemie typu Twitter użytkownik z 20 mln obserwujących publikuje post. Dlaczego czysty *fan-out on write* (wpisywanie do skrzynki każdego obserwującego) zawiesi system?
   * *Kryteria:* pojedynczy zapis generuje 20 mln zapisów w tle; rozwiązanie hybrydowe: *fan-out on write* dla zwykłych kont, *fan-out on read* (dociąganie w czasie odczytu) dla celebrytów.
5. **[Behavioral — Przewaga z Accenture]** Rekruter z firmy produktowej pyta: *„Pracowałeś w consultingu w Accenture — skąd mamy wiedzieć, że nie będziesz tylko bezrefleksyjnie klepać ticketów?”* Jak odpowiadasz?
   * *Kryteria:* praca w niejasnych wymaganiach (*ambiguity*), przekładanie ryzyk technicznych (dług, testy, koszty) na język biznesowy klienta, szybki onboarding i pełny ownership wdrożeń (testy/monitoring/produkcja).
6. **[Behavioral — STAR]** Opowiedz o najtrudniejszym błędzie produkcyjnym lub konflikcie architektonicznym, w którym brałeś udział (zastosuj proporcje S 15% / T 10% / A 55% / R 20%).
   * *Kryteria:* używanie „I” zamiast samego „we”, konkretne kroki diagnostyczne i rozważane alternatywy w Action, mierzalny wynik i lekcja w Result.
