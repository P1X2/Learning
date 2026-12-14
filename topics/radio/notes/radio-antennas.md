---
title: Podstawy teorii anten
topic: radio
tags:
  - radio
  - antennas
  - resonance
  - polarization
  - swr
  - balun
updated: 2026-12-14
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

---

## 8. Balun, UnUn i popularne konstrukcje (`EFHW`, `Random Wire`, `Magnetic Loop`)

* **Balun (*Balanced-to-Unbalanced*):** łączy antenę symetryczną (np. dipol $\lambda/2$) z niesymetrycznym kablem koncentrycznym.
  * Wersja **`1:1`** (dławik prądów współbieżnych / *choke balun*) blokuje spływanie zakłóceń z mieszkania po zewnętrznej stronie oplotu koncentryka (*common-mode noise*).
* **UnUn (*Unbalanced-to-Unbalanced*):** dopasowuje impedancję w konstrukcjach niesymetrycznych zasilanych z końca:
  * **`EFHW` (*End-Fed Half Wave*):** drut o długości $\lambda/2$ zasilany z końca — ponieważ na końcu każdej wielokrotności połówki fali impedancja wynosi ok. `2500–3500 Ω`, stosuje się transformator **`49:1`** lub **`64:1`**.
  * **`Random Wire` (*End-Fed Random Wire*):** drut o długości niebędącej wielokrotnością $\lambda/2$ — przy nadawaniu używa się transformatora **`9:1`** i skrzynki antenowej; przy samym **odbiorze (`RX`)** na małym radiu można go podpiąć bezpośrednio, pamiętając o stratach niedopasowania na części pasm.
* **Pętla magnetyczna (*Magnetic Loop* / `MLA`, np. `YouLoop`):** zwarta pętla czuła głównie na składową magnetyczną ($H$) fali — świetnie wycina lokalne zakłócenia elektryczne (zasilacze, LED-y), ale pętla strojona kondensatorem wymaga ciągłego dostrajania, a pasywna pętla szerokopasmowa (np. `YouLoop`) daje słabszy sygnał na małych radiach bez przedwzmacniacza.

---

## 9. Antena elektrycznie krótka ($< \lambda/10$) vs prawdziwy `Long Wire` ($> 1\lambda$)

![Długość anteny względem fali: krótka, rezonansowa i Long Wire](../resources/antenna-lengths-comparison.svg)

### Antena elektrycznie krótka ($< \lambda/10$, np. teleskop `49 cm` na `7 MHz`)
* **Niska rezystancja promieniowania:** na krótkim odcinku pole elektromagnetyczne ma niemal tę samą wartość wzdłuż całego pręcika, więc rezystancja promieniowania spada do ułamków oma (`~0,01 Ω`) — antena zbiera ułamek energii pełnego dipola.
* **Charakter pojemnościowy:** za krótki drut zachowuje się jak mały kondensator i tym silniej blokuje sygnał, im niższa jest częstotliwość (stąd słaby odbiór `LW` z samego teleskopu po przełączeniu na `CH-5` / `CH-S`).
* **Jak to w ogóle działa w `RX`?** Na falach krótkich i średnich naturalny szum atmosferyczny jest tak wysoki, że krótka antena osłabia *zarówno* sygnał stacji, jak i szum tła w podobnym stopniu — dopóki sygnał jest silniejszy od własnego szumu elektroniki odbiornika, **`SNR` pozostaje taki sam**, a resztę nadrabia wysokoomowy bufor wejściowy i wzmacniacz radia. *(Przy nadawaniu `TX` byłaby to katastrofa — większość mocy poszłaby w ciepło.)*

### Antena dłuższa niż fala ($> 1\lambda$ — prawdziwy `Long Wire`)
* **Rozbicie wiązki na „listki”:** gdy drut ma długość $1\lambda$, $2\lambda$ lub więcej (np. `15 m` drutu w paśmie `10 m` / `28 MHz`, gdzie $\lambda \approx 10{,}7\text{ m}$), fala prądu na drucie tworzy naprzemienne strefy wzmocnień i wygaszeń. Antena zaczyna działać **kierunkowo** — główne listki pochylają się do przodu (pod kątem ok. `30–45°` względem osi drutu), a między nimi powstają martwe strefy.
* **Kolejne rezonanse (harmoniczne):** drut rezonuje dla każdej wielokrotności połówki fali ($\lambda/2$, $1\lambda$, $1{,}5\lambda$, $2\lambda$...). Uwaga: **na końcu drutu każda z tych wielokrotności ma wysoką impedancję** (kilka `kΩ`); parzystość vs nieparzystość ma znaczenie dopiero przy zasilaniu *w środku* anteny.
* **Wniosek praktyczny (`RX`):** przy samym odbiorze w terenie drut `10–15 m` jest świetnym kompromisem na wiele pasm, natomiast w mieście długość należy ograniczyć do ok. **`5–6 m`**, żeby nie zbierać zakłóceń z budynku i nie przesterować radia.
