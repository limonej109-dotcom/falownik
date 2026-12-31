# AGENTS.md — kontekst pracy dla agentów AI

Repozytorium zawiera **projekt dyplomowy (pracę inżynierską)** pisany w LaTeX-u
na szablonie AGH (`Config/EngineeringThesis.cls`). Temat: **jednofazowy falownik
napięcia (mostek H) jako stanowisko laboratoryjne** — projekt, symulacje,
prototyp, badania i ocena przydatności dydaktycznej.

Język pracy i komunikacji: **polski**, z pełną terminologią techniczną.

---

## 1. Sposób pracy (workflow)

- **Agent (Claude) edytuje pliki i robi commity lokalnie. Push do `main`
  na GitHubie tylko na polecenie autora „github”** (ustalone 2026-11-27,
  żeby uniknąć konfliktów z edycjami w Overleafie). Przed pushem zawsze
  `git pull --rebase`.
- **Autor tylko pobiera zmiany (pull) w Overleafie** (synchronizacja
  Overleaf ↔ GitHub) i tam czyta oraz kompiluje pracę.
- Przed każdym pushem agent:
  1. robi `git pull --rebase`, żeby nie nadpisać zmian wprowadzonych w Overleafie,
  2. kompiluje całą pracę (XeLaTeX + BibTeX) i sprawdza, czy nie ma błędów,
     nierozwiązanych odnośników (`??`) ani cytowań,
  3. commituje tylko pliki źródłowe (patrz `.gitignore`), nigdy PDF-a ani
     plików pomocniczych.
- Wiadomości commitów po polsku, krótko i rzeczowo, np.
  `Rozdział 4: dobór tranzystorów MOSFET`.
- Bez pytania **nie zmieniać** `Config/EngineeringThesis.cls` ani strony
  tytułowej. Zmiany w preambule `0_EngineeringThesis.tex` tylko wtedy, gdy są
  potrzebne (np. nowy pakiet), i z opisem w commicie.

## 2. Kompilacja

- Kompilator: **XeLaTeX** (klasa używa `fontspec`). W Overleafie:
  *Menu → Compiler → XeLaTeX*.
- Kolejność: `xelatex → bibtex → xelatex → xelatex`.
- Plik główny: `0_EngineeringThesis.tex`.
- Strona tytułowa wymaga fontów *Inter* i *TeX Gyre Heros* oraz pakietu `svg`
  (logo AGH). Przy kompilacji lokalnej bez tych fontów można tymczasowo
  zakomentować `\thesistitlepagepl` — **nie commitować tej zmiany**.
- Plik `latexmkrc` wymusza XeLaTeX także wtedy, gdy w Overleafie wybrano
  pdfLaTeX. Nie usuwać go.
- Literówka w `Config/IEEEtranDOI.bst` (linia 1440: `"t"$` zamiast
  `"t" change.case$`) została poprawiona 2026-11-16. Wcześniej przez nią
  BibTeX kończył się błędem, a latexmk przerywał kompilację.
- `\titleformat{\chapter}` w `Text/4_Symbols.tex` usuwa numer z tytułu (wykazy). Numerację
  rozdziałów przywraca `\titleformat` w pliku głównym, zaraz po `\include{Text/4_Symbols}`.

## 3. Struktura repozytorium

```
0_EngineeringThesis.tex      plik główny (preambuła, kolejność rozdziałów)
Config/                      klasa, styl bibliografii, Bibliography.bib
Text/                        rozdziały (jeden plik = jeden rozdział)
Pictures/<n>_<Nazwa>/        rysunki danego rozdziału (TikZ .tex, SVG, PNG)
Scripts/                     skrypty generujące dane do rysunków
```

Mapowanie rozdziałów na pliki:

| Nr | Rozdział | Plik |
|----|----------|------|
| — | Wykaz akronimów | `Text/3_Acronyms.tex` |
| — | Wykaz oznaczeń | `Text/4_Symbols.tex` |
| 1 | Wprowadzenie (1.1 Cel i zakres pracy, 1.2 Założenia projektowe, 1.3 Struktura pracy) | `Text/5_Introduction.tex` |
| 2 | Falowniki jednofazowe – podstawy teoretyczne | `Text/6_1_OnePhaseInverters-Theory.tex` |
| 3 | Charakterystyka projektowanego stanowiska laboratoryjnego | `Text/6_2_CharacteristicsOfLaboratorySetup.tex` |
| 4 | Dobór elementów obwodu mocy falownika | `Text/6_3_PowerCircuitProject.tex` |
| 5 | Symulacje | `Text/6_4_Simulations.tex` |
| 6 | Wykonanie modelu falownika | `Text/6_5_InverterPrototype.tex` |
| — | Badania eksperymentalne: wyłączony 2026-12-13 (zakomentowany `\include`), falownik nie zostanie zbudowany przed oddaniem pracy | `Text/6_6_Experiment.tex` |
| 7 | Ocena przydatności dydaktycznej stanowiska | `Text/6_7_DidacticInverterUsage.tex` |
| — | Podsumowanie | `Text/7_Summary.tex` |

Stan na 2026-11-16: **rozdział 2 napisany w całości**, pozostałe rozdziały to
szkielety z nagłówkami podrozdziałów.

## 4. Konwencje redakcyjne (AGH)

- Forma bezosobowa („zaprojektowano”, „przyjęto”), bez „ja”/„my”.
- **Twarde spacje** po jednoliterowych wyrazach: `w~`, `z~`, `i~`, `a~`, `o~`,
  `u~` (bez „sierotek” na końcu wiersza).
- Etykiety w stylu szablonu: `\label{chap: Tytuł rozdziału}`,
  `\label{sec: Tytuł podrozdziału}`, a dla obiektów: `fig:…`, `tab:…`,
  `eq:…`. Do innych rozdziałów odwoływać się przez `\ref{chap: …}`, nie przez
  numer wpisany na sztywno.
- Wzory numerowane w obrębie rozdziału. Po wzorze objaśnienie symboli
  w środowisku szablonu:
  ```latex
  gdzie:
  \begin{conditions}
    U_\mathrm{DC} & napięcie DC-link, \\
    f_\mathrm{s}  & częstotliwość łączeń.
  \end{conditions}
  ```
- W podrozdziale 4.3 wzór punktu pracy (`eq:punkt-pracy`) zostaje **w jednej linii,
  po przecinku** (decyzja autora 2026-12-07). Nie rozbijać go na `aligned`.
- Podrozdział 4.3 uproszczony 2026-12-11 (prośba autora): wzorów, które są w materiałach
  autora, nie wyprowadzać — podać wzór końcowy z odwołaniem (Mohan 2012 s. 202 i 119,
  Mohan 2003 podrozdz. 9-3-2 – do sprawdzenia), potem podstawienie i wynik.
- Rysunki: podpis **pod** rysunkiem, tabele: podpis **nad** tabelą. Pod
  każdym rysunkiem i tabelą linia ze źródłem:
  pod **rysunkiem**: program + źródło wzoru, np.
  `\zrodlo{opracowanie własne w~programie \LaTeX{} (pakiet circuitikz), wzorowano
  na~\cite[…]{…}}`; bez „na podstawie”. **Bez dopisku o narzędziu AI** (decyzja autora
  2026-12-11; dopisek usunięty ze wszystkich rysunków).
  Pod **tabelą** nadal `opracowanie własne` albo `opracowanie własne na podstawie~\cite{…}`.
- Rysunki rysowane w TikZ/circuitikz/pgfplots jako osobne pliki
  w `Pictures/<n>_<Nazwa>/` i wstawiane przez `\input{Pictures/...}`.
- Indeksy dolne opisowe pismem prostym: `U_\mathrm{DC}`, `f_\mathrm{s}`.
- Liczby z jednostkami przez `siunitx` (`\SI{100}{\volt}`); przecinek
  dziesiętny (`locale = PL`).
- Cytowania: `\cite{klucz}`, wpisy w `Config/Bibliography.bib`, styl
  `IEEEtranDOI`. Nie wymyślać pozycji literaturowych. Jeśli danych nie da się
  zweryfikować, oznaczyć wpis komentarzem `% UZUPEŁNIĆ`.
- **Cytowania z lokalizacją w źródle** (żeby autor mógł zweryfikować):
  `\cite[s.~200]{mohan2003}`, przy kilku źródłach osobne `\cite[...]{...}`
  oddzielone przecinkiem. Gdy numer strony nie jest potwierdzony, podawać
  numer podrozdziału, np. `\cite[podrozdz.~8-5]{mohan2003}`.
  Lokalizacja **nie jest drukowana w PDF** (przełącznik `\pokazstronyfalse`
  w preambule `0_EngineeringThesis.tex`, ustalone z autorem 2026-11-28);
  widać ją tylko w kodzie. `\pokazstronytrue` włącza ją z powrotem.
- **Zasady autora dla źródeł (2026-12-08):** liczba źródeł nie jest ograniczona; nie
  używać źródeł trudno dostępnych, których nie da się zweryfikować. Cytowanie stawiać
  przy zdaniu, które z danego źródła pochodzi (a nie zbiorczo na końcu akapitu).
- Preferowane źródła autora (są w projekcie): `mohan2003` (Mohan, Undeland,
  Robbins, 3. wyd. – skan bez warstwy tekstowej, strony 200–203 potwierdzone
  zrzutami ekranu autora), `mohan2012` (Mohan, *Power Electronics: A First
  Course*, numeracja stron sprawdzona w tekście) oraz `instrukcja` (strony
  sprawdzone w tekście), `horowitz2018a`/`horowitz2018b` (Horowitz, Hill,
  *Sztuka elektroniki* cz. 1 i 2, WKŁ 2018 – autor ma egzemplarz; strony
  to początki podrozdziałów wg spisu treści). Źródła zewnętrzne tylko z DOI
  lub linkiem.

### Oznaczenia używane w pracy (trzymać się ich konsekwentnie)

| Symbol | Znaczenie |
|--------|-----------|
| `U_\mathrm{DC}` | napięcie DC-link |
| `C_\mathrm{DC}` | pojemność DC-link |
| `U_\mathrm{DC}` | napięcie DC-link; domyślnie znamionowe 48 V (praca do 100 V, próg OV 120 V). Symbolu U_DC,n NIE używać |

Nazewnictwo (zmienione przez autora 2026-12-06): zawsze „DC-link” (nieodmienne: „kondensatory
DC-link”, „napięcie DC-link”, „z~DC-link”), nie „obwód prądu stałego”, „magistrala DC” ani
„obwód pośredniczący”. Objaśnienie w wykazie akronimów.

Oznaczenia z podrozdziału 4.3 (2026-12-02, dobrane tak, by nie kolidowały z innymi rozdziałami):
`i_\mathrm{DC}`, `I_\mathrm{DC}`, `i_{\mathrm{DC}2}` (prąd pobierany przez mostek, nie `i_d`,
bo `I_\mathrm{D}` zostaje dla prądu drenu w 4.4), `C_\mathrm{fol}`/`u_\mathrm{fol}` (kondensatory
foliowe, bo `\mathrm{f}` = filtr, np. `L_\mathrm{f}`), `L_\mathrm{o}` (indukcyjność obciążenia),
`N_\mathrm{C}` (liczba kondensatorów, bo `n` = rząd harmonicznej w rozdz. 2), `U_\mathrm{R}` (napięcie
znamionowe kondensatora), `L_\sigma` (indukcyjność pętli komutacyjnej).
| `u_\mathrm{o}`, `i_\mathrm{o}` | napięcie i prąd wyjściowy falownika |
| `u_\mathrm{AN}`, `u_\mathrm{BN}` | napięcia gałęzi A i B względem bieguna N |
| `s_\mathrm{A}`, `s_\mathrm{B}` | funkcje przełączające gałęzi |
| `Q_1`–`Q_4` | tranzystory mostka (gałąź a: Q1 górny, Q2 dolny; gałąź b: Q3 górny, Q4 dolny) |
| `f_\mathrm{s}`, `T_\mathrm{s}` | częstotliwość i okres łączeń (nośnej) |
| `f_1` | częstotliwość podstawowa napięcia wyjściowego |
| `m_\mathrm{a}`, `m_\mathrm{f}` | współczynniki modulacji amplitudowej i częstotliwościowej |
| `t_\mathrm{d}` | czas martwy |
| `L_\mathrm{f}` | indukcyjność dławika filtru wyjściowego |

Nowe oznaczenia i akronimy dopisywać też do `Text/4_Symbols.tex`
i `Text/3_Acronyms.tex`.

## 5. Kontekst techniczny projektu

Dane do kolejnych rozdziałów (3–7). Przed użyciem w tekście warto potwierdzić
z autorem, czy nadal są aktualne.

- **Topologia:** jednofazowy mostek H na tranzystorach MOSFET, 4 w pełni
  izolowane kanały sterowania bramkowego.
- **Zasilanie DC-link:** z zasilacza laboratoryjnego (nie z prostownika
  sieciowego). Napięcie znamionowe **48 V** (zajęcia), praca możliwa do **100 V**,
  zabezpieczenie nadnapięciowe **120 V**,
  prąd **10 A** (próg OC), częstotliwość wyjściowa **50 Hz** (stała), f_s 10–100 kHz.
- **Kondensatory DC:** 2 × 10 µF foliowe (autor 2026-11-30; w pracy nie podawać powodu
  liczby foliowych), dobrane dla najgorszego przypadku (modulacja bipolarna):
  skok prądu mostka 2·Î_o = 20 A → C_fol ≥ 20 µF (spełnione bez zapasu, ΔU_fol = 1 V);
  L_σ ≈ 65 nH (ESL foliowych liczona podwójnie), przepięcie ≈ 14 V.
  Elektrolity (ustalone z autorem 2026-12-06): dobór dla najgorszego przypadku
  (bipolarna) przy napięciu znamionowym U_DC = 48 V (kryterium tętnień 10 % z 48 V →
  C_min = 3,32 mF); napięcia znamionowe względem progu OV U_OV = 120 V (U_R ≥ 132 V).
  W tekście 4.3: 3 × Nichicon LGG2C152MELA45 (1500 µF/160 V, φ25×45, raster 10 mm);
  C1 na stałe, C2 i C3 odłączane. K1 normalna praca (3 szt., 4,5 mF, k_C = 0,74; spełnia
  C_min także przy −20 %), K2 pokaz zbyt małej pojemności (1 szt., 1,5 mF; Î_o ≤ 4,52 A).
  Rozładowanie przyciskiem SW1 przez rezystory R37–R41 (5 × 120 Ω), dioda D3 sygnalizuje
  napięcie (potwierdzone przez autora 2026-11-16, zgodne ze schematem).
- **Tranzystory:** IRFP260MPbF (TO-247AC, 200 V, 50 A, R_DS(on) ≤ 40 mΩ,
  Q_g ≤ 234 nC), montowane w podstawce z zaciskami na płytce mocy
  (potwierdzone przez autora 2026-11-16; wcześniej zakładano IRFP4568PbF).
- **Sterowniki bramkowe:** UCC27511A (4 A / 8 A).
  - Napięcia bramki: V_GS(on) = +12 V, V_GS(off) = −5 V (razem 17 V, przy
    dopuszczalnym zakresie 4,5–18 V).
  - IN+ to sygnał PWM, IN− na GND (może służyć jako sprzętowe wyłączenie).
  - Q_g ≤ 234 nC (IRFP260MPbF), co przy 100 kHz daje średnio ok. 23 mA na kanał.
- **Izolowane zasilanie każdego kanału:**
  - SN6507 (sterownik push-pull), wejście 12 V, UVLO ustawione dzielnikiem.
  - Transformator Würth 750319692 (przekładnia 1,4:1) z uzwojeniem z odczepem
    środkowym i prostownikiem, co daje ok. ±15 V.
  - Własny stabilizator LDO autora (jeden na kanał; NIE TPS7A39 – potwierdzone
    przez autora 2026-11-16), wyjścia +12 V / −5 V względem źródła tranzystora.
    Szczegóły topologii do uzupełnienia.
- **Zabezpieczenie nadprądowe:**
  - Próg 10 A, pomiar 100 mV/A na boczniku: wzmacniacz różnicowy OPA192
    i dwa komparatory TLV1842 (okno ±1 V), zatrzask na bramkach NAND
    SN74LVC2G00 (potwierdzone przez autora 2026-11-16).
  - Sygnały OV/OC przechodzą na stronę mikrokontrolera przez izolator ISO7720.
- **PCB:** KiCad, 4 warstwy, produkcja JLCPCB. Symulacje w ngspice.
- **Do zrobienia:** snubbery RC, filtr wyjściowy LC, pomiar napięcia DC,
  generator PWM z czasem martwym, bezpieczniki wejściowe, filtr EMI,
  zarządzanie temperaturą.

## 6. Otwarte sprawy w tekście

- Uwagi promotora (PDF „V0_SFo”, wprowadzone 2026-12-08). **Zasada autora (2026-12-08):
  tekst wychodzi z wersji sprzed poprawek (`519a0e1`), zmieniane są tylko miejsca zaznaczone
  przez promotora i to, o co prosi autor. Nie przeredagowywać niczego ponad to.**
  Lista zmian: `POPRAWKI_V0_SFo.md`.
  - **Instrukcji laboratoryjnej (`instrukcja`) nie cytujemy** — „instrukcji nie umieszczamy
    w bibliografii”. Wpis został w .bib, ale nie może być cytowany.
  - Terminologia: „gałąź falownika” (nie „gałąź łącznikowa”), „okres/częstotliwość
    przełączania” (nie „łączeń”; „straty łączeniowe” zostają), „potencjał odniesienia”
    (nie „masa”), bez plusa przed $U_\mathrm{DC}$ w tekście i na rysunkach.
  - Uwaga promotora i decyzja autora (2026-12-31): tranzystora nie nazywać „wyłącznikiem”,
    „kluczem” ani samym „łącznikiem”. Pisać „tranzystor”, ewentualnie „łącznik
    energoelektroniczny”. „Wyłącznik napięciowy” (nazwa autora, dawniej „nadnapięciowy”)
    to cały układ: tranzystor i sterowanie jego bramki; sam element to „tranzystor wyłącznika”.
    Tranzystor jest załączony/wyłączony, nie zamknięty/rozwarty.
  - Gałęzie i węzły mostka oznacza się wielkimi literami A i B (uwaga promotora, 2026-12-31):
    $s_\mathrm{A}$, $D_\mathrm{A}$, $u_\mathrm{AN}$, także na rysunkach.
  - Linia źródła pod rysunkami: tylko program (np. draw.io, \LaTeX{}/circuitikz) i źródło
    wzoru, bez dopisku o narzędziu AI (decyzja autora 2026-12-11).
  - Płytki stanowiska: „filtr wejściowy” (dawniej moduł E_IN) i „filtr wyjściowy LC”
    (dawniej płytka LLC). Sterowanie: „mikrokontroler lub układ FPGA”.
  - Objaśnienia symboli dodane przy wzorach wskazanych przez promotora; każdy rysunek ma źródło.
  - Schematy: MOSFET jako `nigfete, solderdot`; źródło przez makro `\zrodloDC`
    (okrąg ze strzałką wewnątrz); kropki tylko w węzłach (nie w narożnikach).
  - Stan zerowy mostka: prąd przez kanały obu załączonych tranzystorów, w jednym wstecznie.
    Opisy dróg prądu w półmostku i stanów aktywnych mostka zostają w pierwotnej wersji
    (bez dopisków o czasie martwym) – decyzja autora.
- Schematy blokowe .drawio eksportowane do PDF headless (viewer drawio + Playwright),
  bez aplikacji draw.io.
- Do uzupełnienia (tabela 3.3): typy izolatorów cyfrowych PWM, bramki OR, komparatora
  OV, stabilizatora LDO i mikrokontrolera/FPGA.

- Wyłącznik nadnapięciowy E_IN (2026-12-07, schemat autora): PMOS Q9, S od strony elektrolitów,
  D od strony mostka. Dioda body Q9 to droga zwrotna energii z obciążenia do elektrolitów
  (opisane w 3.5 i 4.3). Bez niej foliowe 20 µF przy 0,1 H/10 A -> ok. 700 V.
- Elektrolity (autor 2026-12-07): obowiązuje tekst 4.3 (3 × Nichicon LGG2C152MELA45 (2026-12-29 zamiast MELB35: Ø30 nie mieści się na filtr_in) 1500 µF/160 V,
  C1 na stałe, C2 i C3 przez zworki). Autor dostosuje schemat E_IN (obecnie 3 × 2200 µF, wszystkie
  przez zworki JP21–JP23).
- 4.3 (autor 2026-12-07): foliowe 2 × TDK B32774D4106K000 potwierdzone, stoją tuż przy
  tranzystorach. L_o = 100 mH to założenie (L_f i obciążenia jeszcze nieznane); po doborze
  dławika przeliczyć z L_f + L_o. L_el = 50 nH zostaje jako szacunek; autor uznał, że taka
  dokładność wystarczy (2026-12-07).

- Podrozdział 4.1 (napisany 2026-12-07, dodany do repo 2026-12-08): IRFP260MPbF. Oznaczenia:
  `U_{(\mathrm{BR})\mathrm{DSS}}`, `U_\mathrm{DSS}`, `k_\mathrm{U}` (= 1,5 względem U_OV -> 180 V),
  `\hat{I}_\mathrm{Q}` (10 A), `I_\mathrm{Q,rms}` (= Î_o/2 = 5 A), `D_\mathrm{a}(t)`, `P_\mathrm{cond}`
  (szacunek 1 W przy 25 °C), `t_\mathrm{d(off)}`, `t_\mathrm{f}`, `t_\mathrm{d,min}`.
  Dane katalogowe (PD-96293): s. 1 wartości graniczne i R_th, s. 2 charakterystyki.
- Podrozdział 4.3: współczynnik prądu tętnień dla 100 Hz (0,95) z interpolacji liniowej
  60–120 Hz. Obliczenia: `Scripts/obliczenia_rozdz4_kondensator.py`.
- `Config/Bibliography.bib`, wpis `instrukcja`: uzupełnić autorów i rok
  instrukcji „Falowniki jednofazowe – zajęcia symulacyjne” (AGH, KEiASPE).
- Pozycje `barlik1998`, `rashid2014`, `bose2002`, `kjaer2005`, `murai1987`,
  `kazmierkowski2002` są w `Bibliography.bib`, ale od 2026-11-27 nie są cytowane
  (zastąpione źródłami autora z numerami stron).
- Rozdział 2: numery podrozdziałów `mohan2003` (8-2-1, 8-3-x, 8-6; 8-5 już zamieniony na s. 237–239) zamienić
  na numery stron po sprawdzeniu w książce przez autora.
- Rozdział 2, akapit końcowy podrozdziału 2.4: sprawdzić, czy opis
  możliwości stanowiska zgadza się z rozdziałem 3.
- Dane autora, tytuł pracy i promotora w `0_EngineeringThesis.tex` są jeszcze
  przykładowe (z szablonu).

- Filtr wyjściowy LC (4.4, 2026-12-11, decyzja autora: kryteria bez zmian, części z Mousera, jednakowe obudowy,
  koszt): 6 × Bourns 1140-221K-RC (220 µH, Isat 14 A, Irms 7,4 A wg aktualnej karty Bourns; Mouser podaje 11,4 A ze starej karty: prąd przy 5 % spadku L i przyroście temp. 50 °C), w każdym przewodzie 3 szeregowo, 1 na stałe,
  2 zwierane zworkami; n = 3 → L_f = 1,32 mH (bipolarna), n = 1 → 0,44 mH (unipolarna). Kondensatory KEMET C4AF
  (2026-12-29, jak na płytce filtr_out; wcześniej TDK B32796E) w jednej obudowie 20×40×42 mm, raster 37,5 mm:
  2 × 11 µF (C4AF1BW5110F3FK) + 1 × 7,5 µF (C4AF9BW4750F3FK), każdy na osobnej zworce. Symulacje LTspice policzono dla 22 µF
  z ESR 3,2 mΩ i ESL 30 nH (wartości TDK), bez powtarzania.
