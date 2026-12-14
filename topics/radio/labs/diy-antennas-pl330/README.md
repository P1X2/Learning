# Lab: Anteny DIY do Tecsun PL-330 (miasto vs teren)

**Cel:** Zbudowanie i porównanie prostych anten odbiorczych (`RX`) pod **Tecsun PL-330** — osobno pod trudne warunki miejskie (blok z nadajnikiem 5G i zakłóceniami z sieci `230 V`) oraz czysty teren (las, działka, góry).

> [!WARNING]
> **Zasada bezpieczeństwa (BHP):** przed burzą oraz gdy nie korzystasz z radia, **zawsze wypinaj zewnętrzną antenę** z gniazda `3,5 mm` — ładunki elektrostatyczne z powietrza potrafią uszkodzić czułe wejście układu DSP.

---

## 1. Specyfika gniazda `3,5 mm` w PL-330

* **Pinout wtyku:**
  * **`Tip` (czubek)** $\rightarrow$ żyła sygnałowa anteny.
  * **`Sleeve` (kołnierz przy obudowie)** $\rightarrow$ masa (`GND`, opcjonalna przeciwwaga lub oplot koncentryka).
  * **`Ring` (środkowy pierścień we wtyku stereo `TRS`)** $\rightarrow$ **zostawić niepodłączony** (najbezpieczniej użyć wtyku **mono `TS`**).
* **Pasma:** domyślnie gniazdo działa dla **`FM` i `SW`**. Aby odblokować je też dla **`LW` / `MW`**, włącz radio na `LW` lub `MW` i przytrzymaj klawisz **`3`** do napisu **`CH-5`** (na ekranie LCD wygląda tak samo jak **`CH-S`**). Powrót do wewnętrznego ferrytu: przytrzymaj **`3`** do **`CH-A`**.

---

## 2. Projekt 1 (Na start): Modułowy `Random Wire` (`5 m + 5 m + 5 m`) bez lutownicy

![Modułowy Random Wire do Tecsun PL-330](../../resources/diy-random-wire-pl330.svg)

W mieszkaniu w bloku długi drut tylko podnosi poziom miejskich zakłóceń i przesterowuje czułe wejście DSP (teleskop PL-330 ma ok. `49 cm`). Wersja modułowa pozwala wypuścić za okno **tylko `5 m`** w mieście, a w lesie dopiąć kolejne odcinki do **`10–15 m`**.

### Lista zakupów (ok. 20–40 zł)

* **Przewód:** `15–20 m` cienkiej, miękkiej linki miedzianej `LGY 0,5 mm²` lub `0,75 mm²` (najlepiej w jaskrawym kolorze, żeby było ją widać na gałęziach) — unikaj sztywnego drutu jednodrutowego `DY`.
* **Przeciwwaga (opcjonalnie):** `3–4 m` tej samej linki (najlepiej w innym kolorze, np. czarnym) podłączone do masy (`Sleeve`), w terenie rzucane luźno na ziemię (poprawia odbiór na `40 m` / `80 m`).
* **Wtyk `3,5 mm` ze śrubkami (*terminal block*):** najlepiej **mono `TS`** (lub kątowy) — pewniejszy i prostszy w montażu bez lutownicy niż cięcie starych kabli AUX/słuchawek (które mają nieustandaryzowane kolory i trudny do oczyszczenia lakierowany drut).
* **Szybkozłączki do modułów:** `2–3` sztuki **WAGO `221` (2-torowe)** albo skręcane wtyki/gniazda bananowe `2 mm` / `4 mm` (trwalsze niż zwykła goła skrętka, która śniedzieje w wilgoci).
* **Dodatki:** małe zwijadło (np. kształt „H” z plastiku), ok. `10 m` cienkiego sznurka + ciężarek (np. nakrętka `M12`) do przerzucenia przez gałąź, gumki/rzepy do kabli.

### Montaż (bez lutownicy)

1. Zrób **3 odcinki po `5 m`** linki `LGY`. Na końcach zdejmij po ok. `1 cm` izolacji.
2. Pierwszy odcinek przykręć do zacisku **`Tip` (`+`)** we wtyku `3,5 mm`. Przed wtykiem zawiąż luźny **węzeł odciążający**, aby szarpnięcie nie wyrwało żyły ze śrubki.
3. Opcjonalnie przykręć `3–4 m` czarnej linki do zacisku **`Sleeve` (`-`)** jako przeciwwagę.
4. Na drugim końcu modułu `5 m` zamocuj złączkę **WAGO `221`** — w domu używasz tylko tego pierwszego odcinka; w terenie wpinasz w sekundę drugi i trzeci moduł `5 m`.
5. Na końcu najdalszego modułu zawiąż małą pętelkę do podwiązania sznurka (nie przywiązuj gołej miedzi bezpośrednio do mokrej kory).

### Czego oczekiwać w `dBu` / `SNR`?

* **W terenie (las, działka, rzeka):** skok na niższych pasmach `SW` (`3,5–10 MHz`, np. `49 m`, `41 m`, `40 m`) rzędu **`+10` do `+20 dB`** względem fabrycznego teleskopu (`49 cm`) — rośnie zarówno `dBu`, jak i `SNR`.
* **W bloku (np. pod masztem 5G na dachu):** `5G` (`700 MHz – 3,5 GHz`) jest daleko poza zakresem `SW`, ale zasilacze stacji bazowej i elektronika budynku sieją szerokopasmowo. Jeśli rozwiesisz za oknem więcej niż `5–7 m`, wskaźnik **`dBu` poszybuje w górę**, ale **`SNR` może spaść** (szum zagłuszy stacje) lub pojawią się „duchy” stacji (przesterowanie DSP). Wtedy skróć drut do `5 m` lub wróć do samego teleskopu/pętli.

---

## 3. Projekt 2: Prosty dipol balkonowy / terenowy (`Inverted-V`)

Gdy w terenie lub na balkonie masz miejsce na dwa ramiona:
* **Wymiary jednego ramienia:** $L \approx \frac{71{,}25\text{–}73}{f\text{ [MHz]}}$ (np. dla `20 m` / `14,2 MHz` po ok. `5,1 m`; dla `40 m` / `7,1 MHz` po ok. `10,0–10,2 m`).
* **Podłączenie:** jedno ramię do **żyły środkowej** cienkiego koncentryka `50 Ω` (np. lekkiego `RG-174`), drugie do **oplotu**; na końcu koncentryka wtyk `3,5 mm` (`Tip` = żyła środkowa, `Sleeve` = oplot).
* **Ważne w bloku:** sam koncentryk **bez dławika / baluna `1:1`** przy środku anteny nie zatrzyma całkowicie zakłóceń spływających po zewnętrznej stronie oplotu z mieszkania — warto nawinąć kilka zwojów koncentryka na rdzeniu ferrytowym tuż przy punkcie zasilania dipola.

---

## 4. Projekt 3 (Gdy w bloku drut nie daje rady): Pasywna pętla `YouLoop` (układ Möbiusa)

* **Zasada:** `2` półokręgi z koncentryka `RG-174` / `RG-58` (po `1 m`, średnica pętli `~64 cm`), na górze żyła środkowa lewego odcinka lutowana z oplotem prawego i odwrotnie.
* **Korekta techniczna (ważne!):** na dole pętli **balun `1:1`** (np. na małym dwuotworowym rdzeniu ferrytowym BN-73-302 / FT37-43) **nie jest opcjonalny** — bez niego ekran kabla idącego do radia traci symetrię i zaczyna zbierać domowe zakłócenia elektryczne.
* **Uwaga pod PL-330:** pasywny `YouLoop` projektowano pod bardzo czułe SDR-y (np. Airspy HF+ Discovery). Na małym Tecsunie bez przedwzmacniacza sygnał z pętli na `SW` będzie zauważalnie cichszy — ale przy oknie, po obróceniu pętli w „zero” zakłóceń, często pozwala wyłowić stacje zagłuszone w mieszkaniu przez szum elektryczny.
