---
title: Propagacja fal radiowych i skywave
topic: radio
tags:
  - radio
  - propagation
  - skywave
  - ionosphere
  - hf
updated: 2026-12-10
---

# Propagacja fal radiowych i skywave

Jak fale radiowe docierają od nadajnika do odbiornika, dlaczego dzień i noc zmieniają zasięg pasm oraz jak dokładnie działa odbicie jonosferyczne (**skywave**).

---

## 1. Trzy główne drogi fali

1. **Fala przyziemna (*ground wave*):**
   * Ślizga się przy powierzchni Ziemi i lekko ugina za horyzontem.
   * Działa dla **LF** (całą dobę) oraz **MF** (w dzień); stabilny zasięg rzędu dziesiątek–setek kilometrów (nad morzem znacznie dalej niż nad lądem).
2. **Fala bezpośrednia (*line-of-sight*):**
   * Dla **`VHF`, `UHF`, `SHF`** (FM, lotnictwo, PMR, Wi-Fi).
   * Fala leci prosto i przebija jonosferę w kosmos — zasięg zależy od wysokości anteny i przeszkód terenowych.
3. **Fala jonosferyczna (*skywave*):**
   * Dla **HF** (fal krótkich) i nocnego **MF** (fal średnich).
   * Fala trafia w jonosferę (`~60–400 km` nad Ziemią) i wraca na powierzchnię Ziemi na tysiące kilometrów.

---

## 2. Dzień vs noc: warstwy jonosfery w pigułce

* **Warstwa D (najniższa — „gąbka”):**
  * Powstaje **wyłącznie w dzień** pod wpływem Słońca.
  * **Pochłania** fale średnie (`MF`) i dolne fale krótkie (`HF`). Po zachodzie Słońca znika — dlatego wieczorem i w nocy fale średnie i niższe krótkie otwierają się na daleki odbiór.
* **Warstwy E i F (wyższe — „lustra”):**
  * Zawracają fale krótkie ku Ziemi. Im silniejsza jonizacja (dzień, lato, wysokie maksimum słoneczne), tym wyższe częstotliwości potrafią odbić.

### Zasada praktyczna dla HF i MW

* **W dzień:** lepiej pracują **wyższe** pasma HF (`~11–30 MHz`).
* **W nocy:** lepiej pracują **niższe** pasma HF (`~3–10 MHz`) oraz otwierają się dalekie fale średnie (`MW`).

---

## 3. Jak dokładnie działa skywave?

### Refrakcja (zakrzywienie, nie twarde lustro)
Jonosfera to obszar gazu o gęstości wolnych elektronów rosnącej wraz z wysokością. Fala wchodząca ukośnie w coraz gęstsze warstwy stopniowo zakrzywia tor z powrotem w dół. O tym, czy zawróci, decydują:
* **Częstotliwość:** im niższa, tym łatwiej ją zakrzywić (VHF/UHF są „zbyt sztywne” i uciekają w kosmos).
* **Kąt strzału anteny:** im płycej nad horyzontem leci fala, tym dłuższy pojedynczy skok (do ok. `3000–4000 km`).

### Najważniejsze pojęcia

* **Strefa ciszy (*Skip Zone*):** obszar między końcem fali przyziemnej (kilkadziesiąt km) a miejscem, gdzie spada pierwsze odbicie z jonosfery (np. `800–1500 km` dalej). Nadajnika w tym pasie nie słychać, mimo dobrego odbioru dużo dalej.
* **Okno `LUF` – `MUF`:**
  * **`MUF` (*Maximum Usable Frequency*):** najwyższa częstotliwość, która na danej trasie jeszcze zawróci od jonosfery (powyżej niej fale uciekają w kosmos). Najczystszy daleki odbiór często panuje **tuż poniżej `MUF`**.
  * **`LUF` (*Lowest Usable Frequency*):** najniższa częstotliwość, która przebije się przez pochłanianie warstwy D.
* **Wielokrotny przeskok (*Multi-hop*):** fala po spadku na Ziemię odbija się ponownie w niebo (oceany odbijają znacznie lepiej niż suchy ląd czy lód), potrafiąc oblecieć cały glob.
* **`NVIS` (*Near Vertical Incidence Skywave*):** wysłanie niskich częstotliwości (ok. `2–8 MHz`) niemal pionowo w górę daje odbicie w promieniu `0–400 km` wokół nadajnika **bez strefy ciszy** (użyteczne m.in. w górach i łączności kryzysowej).

---

## 4. Pogoda kosmiczna i zjawiska specjalne

* **11-letni cykl słoneczny i `SFI` (*Solar Flux Index*):** przy wysokim `SFI` (`150–250`) otwierają się wysokie pasma (`21–28 MHz`); w minimum (`~70`) aktywność skupia się niżej (`7–14 MHz`).
* **Burze geomagnetyczne (`Kp`):** skok indeksu `Kp` (`5+`) pogarsza odbicie i zwiększa tłumienie w jonosferze, szczególnie na trasach biegnących blisko biegunów.
* **Grey Line:** pas wzdłuż granicy dnia i nocy (warstwa D już zanikła po nocnej stronie, a warstwa F wciąż dobrze odbija) — sprzyja bardzo dalekim połączeniom.
* **Fading:** falowanie głośności na falach krótkich i średnich wynikające z nakładania się kilku odbić o różnej fazie i falowania samej jonosfery.
* **Wyjątki na VHF (FM `87,5–108 MHz`):** inwersja troposferyczna (*tropo*) oraz letnie obłoki *Sporadic-E* potrafią okresowo przenieść sygnały FM na `500–2000 km`.
