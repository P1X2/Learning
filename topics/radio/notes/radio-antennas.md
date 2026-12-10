---
title: Podstawy teorii anten
topic: radio
tags:
  - radio
  - antennas
  - resonance
  - polarization
  - swr
updated: 2026-12-10
---

# Podstawy teorii anten

Antena to najważniejszy element całego toru radiowego — dobra antena wyniesiona na zewnątrz daje znacznie większą poprawę odbioru niż droższe radio postawione w środku mieszkania.

---

## 1. Czym jest antena i zasada wzajemności

Antena tłumaczy prąd zmienny płynący w przewodniku na falę elektromagnetyczną w powietrzu (i odwrotnie):

* **Przy nadawaniu:** szybkozmienny prąd w drucie wytwarza drgające pola elektryczne ($E$) i magnetyczne ($H$), które odrywają się i biegną w przestrzeń.
* **Przy odbiorze:** przelatująca fala wzbudza w przewodniku mikroskopijne napięcie (często rzędu mikrowoltów), które trafia do odbiornika.
* **Zasada wzajemności:** dobra antena nadawcza jest równie dobrą anteną odbiorczą (ma tę samą kierunkowość i impedancję w obie strony).

---

## 2. Długość anteny i rezonans ($\lambda/2$ oraz $\lambda/4$)

![Rezonans anteny: dipol półfalowy i monopol ćwierćfalowy](../resources/antenna-resonance.svg)

Antena działa najwydajniej, gdy jest w **rezonansie** z falą ($\lambda\text{ [m]} \approx \frac{300}{f\text{ [MHz]}}$):

* **Dipol półfalowy ($\lambda / 2$):**
  * Dwa ramiona po $\lambda/4$ rozciągnięte w przeciwne strony (w praktyce drut ma ok. `95%` połowy fali, tj. $\approx \frac{142,5}{f\text{ [MHz]}}$, przez efekt końcowy).
  * Przykłady: na FM `100 MHz` ($\lambda = 3\text{ m}$) dipol ma **`~1,5 m`**; na `7 MHz` ($\lambda \approx 43\text{ m}$) ma aż **`~20–21 m`**.
  * **Rozkład prądu ($I$) i napięcia ($U$):** na końcach drutu prąd zatrzymuje się ($I = 0$) i rośnie tam napięcie ($U$); dokładnie w środku prąd jest maksymalny, a napięcie niskie (impedancja ok. `73 Ω` w wolnej przestrzeni).
* **Antena ćwierćfalowa ($\lambda / 4$ — monopol / teleskop / „bat”):**
  * Ma długość jednej czwartej fali (np. `~75 cm` na FM `100 MHz`, `~17 cm` na PMR `446 MHz`).
  * Brakującą drugą połówkę tworzy **przeciwwaga (*ground plane*)** — dach samochodu, ziemia, przeciwwagi drutowe albo masa obudowy radia i ciało operatora, działające jak **lustro elektryczne** (impedancja spada o połowę, do ok. `36 Ω`).
* **Za krótka antena (np. teleskop `60 cm` na `7 MHz`):** stawia prądowi duży opór pojemnościowy i zbiera znacznie mniej sygnału. Przy odbiorze wzmacniacz radia nadrabia czułością (ale kawałek drutu `5–10 m` za oknem daje duży skok jakości); przy nadawaniu krótkie anteny „wydłuża” się elektrycznie cewką kosztem sprawności.

---

## 3. Polaryzacja (pionowa vs pozioma)

![Polaryzacja fali radiowej i strata przy obrocie anteny](../resources/antenna-polarization.svg)

* Fala składa się ze sprzężonych pól **elektrycznego ($E$)** i **magnetycznego ($H$)** ustawionych pod kątem `90°`. O nazwie polaryzacji decyduje kierunek drgań **pola elektrycznego ($E$)**.
* **Dopasowanie kąta:** antena ustawiona równolegle do pola $E$ ($0°$) odbiera `100%` energii; przy odchyleniu o kąt $\theta$ moc spada jak $\cos^2(\theta)$. Obrót o **`90°`** (polaryzacja krzyżowa) tłumi sygnał o ok. **`20 dB`** (czyli `100×` mniej mocy) w terenie otwartym.
* **W praktyce:**
  * **`VHF` / `UHF` (służby, PMR, lotnictwo, większość lokalnego FM):** dominuje polaryzacja **pionowa**.
  * **`HF` (skywave):** jonosfera z polem magnetycznym Ziemi losowo obraca polaryzację fali (rotacja Faradaya), więc w odbiorze liczy się głównie to, że **poziomy drut w bloku często łapie mniej domowych zakłóceń** niż pionowy.

---

## 4. Kierunkowość i zysk (`dBi` vs `dBd`)

![Kierunkowość i zysk anten: bat, dipol, Yagi i ferryt](../resources/antenna-patterns.svg)

Antena pasywna nie tworzy energii z powietrza — **zysk** polega na skupieniu wiązki w wybranych kierunkach kosztem innych:

* **`dBi` vs `dBd`:**
  * **`dBi`** — względem teoretycznej anteny izotropowej (kula `360°` w 3D).
  * **`dBd`** — względem zwykłego dipola półfalowego (który sam ma już `2,15 dBi` w bok). Przelicznik: $\text{dBi} = \text{dBd} + 2{,}15$.
* **Pionowy bat ($\lambda/4$):** zbiera równo `360°` w poziomie (jak żarówka), ale ma martwy stożek nad czubkiem.
* **Dipol ($\lambda/2$):** z góry ma kształt ósemki — maksimum bokami, głębokie „zera” na końcach drutu.
* **Yagi (kierunkowa):** dłuższy **reflektor** z tyłu + zasilany **dipol** + krótsze **direktory** z przodu skupiają wiązkę w przód (`~6–15 dBi`), wycinając zakłócenia z boków i z tyłu.
* **Antena ferrytowa (w środku radia na LW/MW):** cewka na rdzeniu reaguje głównie na **pole magnetyczne ($H$)**. Odbiera maksymalnie bokami pręta i ma bardzo głębokie **„zero”** w jego osi — obracając radiem można wycelować zerem w źródło lokalnych zakłóceń (zasilacz, TV).

---

## 5. Impedancja (`50 Ω` / `75 Ω`) i `SWR`

![Impedancja i współczynnik fali stojącej SWR](../resources/antenna-impedance-swr.svg)

Aby energia przeszła sprawnie między radiem, kablem koncentrycznym a anteną, elementy powinny mieć zgodną **impedancję falową**:
* Radiokomunikacja, krótkofalarstwo, SDR: **`50 Ω`**.
* Telewizja i radiofonia FM: **`75 Ω`**.

**`SWR` (*Standing Wave Ratio*):** miara dopasowania anteny do kabla i radia:
* Przy **odbiorze** wysoki `SWR` oznacza jedynie stratę części sygnału (niczego nie uszkodzi).
* Przy **nadawaniu** niedopasowana antena odbija część mocy z powrotem kablem do radia — co grozi przegrzaniem i uszkodzeniem końcówki mocy.

---

## 6. Antena ferrytowa w praktyce (`LW` / `MW`)

* **Jak działa:** wewnątrz radia leży poziomy pręt z kruchego ferrytu owinięty cewką. Ponieważ fale długie i średnie mają setki–tysiące metrów długości, ferryt skupia składową magnetyczną ($H$) fali w małym rdzeniu zamiast wielkiego drutu.
* **Obsługa na co dzień:** na `LW`/`MW` teleskop nie pracuje (w Tecsunie PL-330 domyślny tryb **`CH-A`** słucha wyłącznie z ferrytu; przytrzymanie **`3`** na włączonym radiu przełącza na **`CH-5`**, czyli teleskop i gniazdo `3,5 mm`).
* **Kierunkowość:** przód i tył obudowy dają maksymalny odbiór, a lewy i prawy bok to „martwe punkty” (*null*) — obracając radiem jak kompasem można wyciszyć zakłócenia z ładowarek i zasilaczy.
* **Zewnętrzna pętla / drut:** prosta pętla nawinięta z drutu postawiona obok radia sprzęga się z ferrytem magnetycznie (często daje w bloku czystszy efekt niż długi drut w `CH-5`).

---

## 7. Przesterowanie odbiornika (*overload*)

* **Co to jest:** sytuacja, w której do układu wejściowego lub DSP wpada z anteny zbyt silny sygnał naraz i przekracza górny zakres układu.
* **Objawy:** „duchy” silnych stacji (np. przebijający FM lub `225 kHz`) na innych częstotliwościach (intermodulacja), „oślepienie” przez układ **`AGC`** (słabe stacje DX znikają, bo silny sygnał skręca czułość radia w dół) oraz charczenie dźwięku.
* **W praktyce na małym radiu DSP:** do przenośnego odbiornika (jak Tecsun PL-330) lepiej używać krótkiego drutu (**`3–8 m`** na `SW`) niż `20–30 m` przewodu w mieście, bo krótszy drut rzadziej przesterowuje czułe wejście.
