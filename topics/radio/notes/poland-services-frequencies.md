---
title: Pasma służb w Polsce (zestawienie i odbiór)
topic: radio
tags:
  - radio
  - poland
  - vhf
  - uhf
  - frequencies
updated: 2026-12-10
---

# Pasma służb w Polsce

Większość służb publicznych, ratowniczych i transportowych w Polsce nadaje w pasmach **VHF** i **UHF** (powyżej standardowego radia FM `64–108 MHz`).

> [!IMPORTANT]
> **Ograniczenie Tecsun PL-330 i PL-520:** Oba odbiorniki kończą się na `30 MHz` (SW) oraz `108 MHz` (FM). **Nie odbiorą** pasma lotniczego (`108–137 MHz`) ani pasm VHF/UHF służb (`148–470 MHz`). Do ich nasłuchu potrzebny jest skaner częstotliwości lub odbiornik SDR.

---

## Główne pasma w Polsce

| Służba | Zakres częstotliwości | Tryb / System | Status (analog vs szyfrowanie) |
| :--- | :--- | :--- | :--- |
| **Państwowa Straż Pożarna (PSP) i OSP** | `148,6625 – 149,3375 MHz` (VHF) | NFM (analog), lokalnie DMR/TETRA | W większości powiatów nadal **otwarty analog** (np. KSW `149,000 MHz`, KG PSP `149,025 MHz`); w dużych miastach stopniowo wdrażana cyfra. |
| **Policja** | `164,525 – 168,475 MHz`, `172 – 174 MHz` (VHF), `380 – 390 MHz` (TETRA), `450 – 463 MHz` (UHF) | **TETRA**, **DMR / MOTOTRBO**, starsze analog/EDACS | W miastach i większości jednostek łączność jest **cyfrowa i szyfrowana** (nie do odsłuchania zwykłym skanerem). Analog zdarza się już rzadko. |
| **Pogotowie Ratunkowe (PRM / LPR)** | `168,525 – 169,150 MHz` (VHF) | NFM (analog) lub DMR | Coraz częściej przenoszone do **szyfrowanego DMR** i LTE/5G (SWD PRM), choć część kanałów lokalnych oraz `169,000 MHz` (powiązany z HEMS/LPR) bywa aktywna analogowo. |
| **Lotnictwo (TWR, APP, ACC, ATIS)** | `117,975 – 137,000 MHz` (nawigacja `108 – 117,975 MHz`) | **AM** | **Otwarte i nieszyfrowane** na całym świecie (cywilne). Wymaga odbiornika z pasmem lotniczym (*Airband*, modulacja AM). |
| **Służby morskie / SAR** | ok. `156 – 162 MHz` (VHF Marine), kanał 16: `156,800 MHz` | NFM (analog), DSC (kanał 70) | **Otwarte** pasmo międzynarodowe (ratownictwo SAR, kapitanaty, statki). |
| **Kolej (PKP)** | `150,050 – 154,775 MHz` (VHF) | NFM (analog) | Nadal szeroko używana **łączność analogowa** (radiotelefony pociągowe, dyżurni ruchu, manewry). |
| **TOPR** | okolice `150 – 154 MHz` (np. `150,975`, `151,225`, `153,625 MHz`) | NFM (analog) | Łączność lokalna w Tatrach. |
| **GOPR** | okolice `78 – 83 MHz` (VHF Low-Band, m.in. ok. `78,1625 / 78,1875 MHz`) | NFM (analog) | Pasmo niższe niż standardowe FM (`87,5–108 MHz`). |

---

## Kontekst prawny (Polska)

* Samo posiadanie odbiornika lub skanera radiowego (wyłącznie do odbioru) jest legalne i nie wymaga zezwolenia.
* **Wykorzystywanie i rozpowszechnianie** informacji nieprzeznaczonych dla ogółu pozyskanych z nasłuchu służb jest zabronione przez prawo, podobnie jak jakiekolwiek nieuprawnione nadawanie na tych częstotliwościach.
