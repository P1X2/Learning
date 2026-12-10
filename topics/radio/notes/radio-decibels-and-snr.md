---
title: Decybele (dB), dBu (dBµV) i SNR w radiu
topic: radio
tags:
  - radio
  - decibels
  - snr
  - dbuv
updated: 2026-12-10
---

# Decybele (`dB`), `dBu` (`dBµV`) i `SNR`

Jak działają decybele w radiotechnice oraz co dokładnie oznaczają wskaźniki **`dBu`** i **`SNR`** na ekranie odbiornika.

---

## 1. Po co używa się decybeli (`dB`)?

W radiu sygnały mają ogromną rozpiętość — nadajnik wysyła np. `100 000 W`, a do anteny z drugiego końca świata dociera `0,000000000001 W`. Dodatkowo ludzkie ucho odbiera głośność logarytmicznie.

Zamiast mnożyć i dzielić przez miliony, skala logarytmiczna (**decybele**) zamienia mnożenie na zwykłe **dodawanie i odejmowanie** (np. zysk anteny `+6 dB`, strata kabla `-2 dB`, wzmacniacz `+10 dB` $\rightarrow$ razem `+14 dB`).

### Trzy progi w pamięci (dla MOCY)

* **`+3 dB`** = `2×` więcej mocy (`-3 dB` = połowa mocy)
* **`+10 dB`** = `10×` więcej mocy (`-10 dB` = `1/10` mocy)
* **`+20 dB`** = `100×` więcej mocy (`-20 dB` = `1/100` mocy)
* **`+30 dB`** = `1000×` więcej mocy

*(Dla **napięcia** wartości dB są dwa razy większe, ponieważ moc rośnie z kwadratem napięcia: **`+6 dB` = `2×` napięcia**, **`+20 dB` = `10×` napięcia**.)*

---

## 2. Co oznacza samo `dB` vs `dBm` / `dBi` / `dBµV`?

* **`dB` (samo)** to zawsze tylko **stosunek / porównanie** dwóch wielkości (np. `SNR = 20 dB` znaczy, że moc stacji jest `100×` większa niż szum tła).
* Dopisana litera na końcu podaje **punkt odniesienia** (względem czego liczymy stosunek):
  * **`dBm`** — moc względem `1 mW` (np. `20 dBm` = `100 mW`).
  * **`dBi` / `dBd`** — zysk anteny względem anteny izotropowej / dipola.
  * **`dBµV`** (na ekranie Tecsuna skracane jako **`dBu`**) — napięcie względem `1 µV` (`0,000001 V`).

---

## 3. Czym jest `dBu` (`dBµV`) na ekranie Tecsuna?

Wyświetlacz Tecsuna nie ma greckiej litery `µ` ani miejsca na `µV`, więc pokazuje skrót **`dBu`**, co oznacza dokładnie **`dBµV`**.

Porównujesz tu **łączne napięcie wywołane na antenie** (stacja + lokalne zakłócenia razem) do umownej „jedynki” = **`1 µV`**:

$$\text{stosunek} = \frac{\text{napięcie z anteny}}{1\text{ µV}}$$

| Odczyt (`dBu` = `dBµV`) | Ile razy więcej niż `1 µV`? | Napięcie na antenie | Interpretacja |
| :--- | :--- | :--- | :--- |
| **`0 dBu`** | `1×` | `1 µV` | Bardzo słaby sygnał (granica szumu) |
| **`20 dBu`** | `10×` | `10 µV` | Słaby / umiarkowany sygnał (częste na SW) |
| **`40 dBu`** | `100×` | `100 µV` | Dobry, mocny sygnał |
| **`60 dBu`** | `1000×` | `1000 µV` (`1 mV`) | Bardzo silna stacja (np. lokalny FM) |
| **`80 dBu`** | `10 000×` | `10 000 µV` (`10 mV`) | Potężny nadajnik tuż obok |

*(Uwaga poza radiem: w sprzęcie audio/studyjnym `dBu` oznacza odniesienie do `0,775 V`, ale w odbiornikach Tecsun jest to skrót od `dBµV`.)*

---

## 4. `dBu` vs `SNR` w praktyce (analogia z barem)

* **`dBu` (`dBµV`)** = **łączny hałas w barze** (głos znajomego + muzyka + gwar tłumu razem, odniesione do `1 µV`). Samo wysokie `dBu` nie oznacza dobrego odbioru — szumiąca ładowarka też nabija `dBu`.
* **`SNR` (*Signal-to-Noise Ratio*, w `dB`)** = **stosunek głosu znajomego do gwaru tłumu**, czyli na ile sama stacja wystaje ponad szum tła:
  * **`0–3 dB`:** sam szum albo ledwo słyszalny sygnał.
  * **`5–12 dB`:** słaba stacja, ale mowę często da się już zrozumieć.
  * **`15–25+ dB`:** czysty, stabilny odbiór (na FM przy ok. `20+ dB` włącza się czyste stereo).

**Wniosek w praktyce:** jeśli przy obracaniu radia lub wyjściu na balkon **`dBu` spada** (np. z `45` na `25`), a **`SNR` rośnie** (np. z `3` na `18`), to **odciąłeś lokalne zakłócenia** i uzyskałeś znacznie czystszy odbiór.
