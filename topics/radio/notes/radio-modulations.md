---
title: Modulacje radiowe — CW, AM, SSB, FM i cyfra
topic: radio
tags:
  - radio
  - modulations
  - cw
  - am
  - ssb
  - fm
updated: 2026-12-10
---

# Modulacje radiowe (`CW`, `AM`, `SSB`, `FM`)

Sama czysta fala radiowa (np. `7200 kHz` albo `100 MHz`) to niema **fala nośna (*carrier*)**. **Modulacja** to sposób nadrukowania na niej informacji (głosu, muzyki, telegrafii lub danych) poprzez zmianę wybranego parametru fali: jej włączania/wyłączania, wysokości (**amplitudy**), **częstotliwości** albo **fazy**.

---

## Zbiorcze porównanie

![Podsumowanie porównawcze modulacji: CW vs AM vs SSB vs FM](../resources/modulation-summary.svg)

| Modulacja | Co się zmienia? | Szerokość kanału | Rozkład mocy | Odporność na trzaski | Gdzie dominuje |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`CW`** | Włącz / wyłącz nośną | `~0,1 – 0,5 kHz` | Tylko impulsy | Bardzo wysoka | HF (krótkofalarstwo, radiolatarnie) |
| **`AM`** | Amplituda całej fali | `~5 – 10 kHz` | ~`67%` w nośną, ~`33%` w obie wstęgi | Niska | LF, MF, HF (radiofonia), VHF (lotnictwo) |
| **`SSB`** (`LSB`/`USB`) | Jedna wstęga amplitudy | `~2,2 – 3 kHz` | `100%` w jedną wstęgę (w ciszy `0 W`) | Średnia / wysoka | HF (krótkofalowcy, statki, lotnictwo oceaniczne) |
| **`FM`** (`NFM`/`WFM`) | Częstotliwość chwilowa | `12,5–25 kHz` (NFM)<br>`~150–200 kHz` (WFM) | Stała (`100%` cały czas) | Wysoka (limiter) | VHF, UHF (radio FM, służby, PMR, PKP) |

---

## 1. `CW` (*Continuous Wave* — telegrafia / Morse)

![CW — przebieg czasowy i widmo częstotliwościowe](../resources/modulation-cw.svg)

* **Fizyka i widmo:** nadajnik generuje czystą falę sinusoidalną i przerywa ją kluczem telegraficznym (*On-Off Keying*). Aby nie powstawały szerokie trzaski na sąsiednich kanałach (*key clicks*), zbocza impulsu są lekko zaokrąglone — dzięki temu sygnał zajmuje zaledwie `100–500 Hz`.
* **Odbiór przez `BFO`:** w zwykłym trybie `AM` słychać by było tylko ciche stukanie. W trybie `CW` lub `SSB` odbiornik dodaje lokalny oscylator (**BFO**) przesunięty np. o `600–800 Hz`, tworząc w głośniku wyraźny, czysty ton.
* **Zasięg:** filtr w odbiorniku można zawęzić do `250–500 Hz`, wpuszczając kilkukrotnie mniej szumu niż przy głosie — daje to kilkanaście dB przewagi w trudnych warunkach.

---

## 2. `AM` (*Amplitude Modulation* — modulacja amplitudy)

![AM — przebieg czasowy i widmo częstotliwościowe](../resources/modulation-am.svg)

* **Fizyka i widmo:** częstotliwość nośnej ($f_c$) jest stała, zmienia się jej wysokość (amplituda) w rytm dźwięku $f_m$. W widmie powstają 3 elementy: nośna ($f_c$), górna wstęga ($f_c + f_m$, `USB`) oraz dolna wstęga ($f_c - f_m$, `LSB`).
* **Rozkład mocy (przy 100% modulacji):** ok. **`67%` (2/3)** mocy idzie w stałą nośną bez zmiennej informacji, a pozostałe **`33%`** dzieli się po równo (`16,7%` + `16,7%`) między dwie identyczne kopie dźwięku po obu stronach.
* **Szerokość pasma:** $BW = 2 \cdot f_{m,\max}$ (np. dla dźwięku do `4,5 kHz` w Europie kanał ma `9 kHz`).
* **Wady i zjawiska w praktyce:**
  * Przemodulowanie ($>100\%$) obcina obwiednię do zera, powodując zniekształcenia i zakłócenia sąsiednich kanałów (*splatter*).
  * Burze, silniki i zasilacze generują skoki amplitudy = trzaski w głośniku.
  * **Fading selektywny:** zniekształcenia od falowania nośnej lub jednej wstęgi w jonosferze ratuje **detekcja synchroniczna (`SYNC`)** lub odsłuch jednej wstęgi w `SSB`.
* **Dlaczego w lotnictwie (`118–137 MHz`) nadal używa się AM?** Gdy dwie osoby nadają jednocześnie, słychać obie naraz (brak efektu przechwytu jak w FM).

---

## 3. `SSB` (*Single Sideband* — `LSB` i `USB`)

![SSB — przebieg czasowy i widmo częstotliwościowe](../resources/modulation-ssb.svg)

* **Fizyka i przewaga nad AM:** z sygnału `AM` wycina się (tłumi o `40–60 dB`) falę nośną oraz jedną z dwóch lustrzanych wstęg. W ciszy nadajnik nie wysyła prawie żadnej mocy, a podczas mowy **`100%` energii** trafia w jedną wstęgę o szerokości ok. **`2,4–3 kHz`** (moc podaje się jako **PEP** — *Peak Envelope Power*).
* **Rola BFO przy odbiorze:** odbiornik musi odtworzyć brakującą nośną dokładnie w punkcie `0 Hz`. Odstrojenie o `+150 Hz` przesuwa głos w górę („kaczor Donald”), a w drugą stronę — w dół (dudnienie); z tego powodu `SSB` nie nadaje się do muzyki. Pomylenie `LSB` z `USB` odwraca widmo dźwięku i daje niezrozumiały bełkot.
* **Konwencja w eterze:**
  * Krótkofalowcy poniżej `10 MHz` (np. `80 m`, `40 m`): zazwyczaj **`LSB`**.
  * Krótkofalowcy powyżej `10 MHz` (np. `20 m`, `15 m`, `10 m`) oraz służby użytkowe (morskie, lotnicze na HF) na każdej częstotliwości: **`USB`**.

---

## 4. `FM` (*Frequency Modulation* — modulacja częstotliwości)

![FM — przebieg czasowy i widmo częstotliwościowe](../resources/modulation-fm.svg)

* **Fizyka i dewiacja ($\Delta f$):** amplituda fali jest stała (`100%` mocy przez cały czas). Głośność audio decyduje o skali wychylenia częstotliwości (**dewiacji $\Delta f$**), a wysokość tonu — o tempie tego wychylenia.
* **Reguła Carsona (szerokość kanału):**

  $$BW \approx 2 \cdot (\Delta f + f_{m,\max})$$

  * **`NFM` (służby, PKP, PMR446, VHF/UHF):** $\Delta f = \pm 2,5\text{ kHz}$ (kanał `12,5 kHz`) lub $\pm 5\text{ kHz}$ (kanał `25 kHz`).
  * **`WFM` (radiofonia `87,5–108 MHz`):** $\Delta f = \pm 75\text{ kHz}$; sygnał MPX mieści sumę `L+R` (`0–15 kHz`), pilot `19 kHz`, podnośną stereo `L-R` (`38 kHz`) i `RDS` (`57 kHz`), zajmując ok. `150–200 kHz`.
* **Czystość dźwięku i ograniczenia:**
  * **Limiter** ścina zakłócenia amplitudy (trzaski/burze).
  * **Pre-emfaza / de-emfaza (`50 µs` w Europie, `75 µs` w USA)** tłumi wysoki szum FM.
  * **Efekt przechwytu (*capture effect*):** silniejszy sygnał całkowicie przykrywa słabszy.
  * **Próg FM:** poniżej pewnego SNR sygnał gwałtownie przechodzi w biały szum (w przeciwieństwie do stopniowego cichnięcia w `AM`/`SSB`).

---

## 5. Most do modulacji cyfrowych (`FSK`, `PSK`, `QAM`)

* **`FSK`** (np. RTTY, APRS): „skokowy FM” — przełączanie między dyskretnymi częstotliwościami dla bitów.
* **`PSK`** (np. PSK31, satelity): skokowe zmiany **fazy** fali.
* **`QAM`** (Wi-Fi, LTE, 5G, DVB-T): jednoczesna zmiana **amplitudy i fazy** na siatce punktów (np. `64-QAM` koduje `6` bitów na symbol).
