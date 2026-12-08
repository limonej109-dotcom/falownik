# Poprawki po uwagach promotora (PDF „Praca_Inz_FilipSzczęsny_V0_SFo”)

Wprowadzone 2026-12-08, commit `91af39b`. Uwagi promotora podane w cudzysłowie.

## Strona tytułowa i wykazy
- Strona tytułowa (znak „?” przy danych z szablonu):
  - tytuł PL: „Projekt i realizacja jednofazowego falownika napięcia do zastosowań dydaktycznych”,
  - tytuł EN: „Design and implementation of a single-phase voltage source inverter for educational purposes”,
  - autor: Filip Szczęsny; kierunek: Elektrotechnika; opiekun: dr inż. Szymon Folmer; Kraków, 2027.
- Wykaz akronimów („To nie są akronimy z Pańskiej pracy”): usunięte pozycje z szablonu (HVGDCC, CoolMOS, BMS, IoT, LCD, GPU itd.). Wpisane akronimy z pracy: AC, ADC, AI, DC, DC-link, ELV, ESL, ESR, FFT, FPGA, GPIO, IGBT, LDO, MOSFET, OC, OV, PCB, PWM, SPWM, UPS, VSI.
- Wykaz oznaczeń (obwiedziony): zamiast przykładowych wpisów 27 symboli używanych w pracy, m.in. C_DC, C_fol, D_a, f_1, f_s, I_DC,max, i_DC, k_C, L_f, L_σ, m_a, m_f, s_a, s_b, T_s, t_d, U_OV, Û_o(n), φ, ω_1.

## Rozdział 2 – tekst
- Wstęp rozdziału („Powtórzenia”, „Proszę zastanowić się nad stylistyką”): przepisany od nowa, bez powtarzania „falownik” i bez „gałąź łącznikowa”.
- 2.1, falowniki prądu („Po co wchodzimy w tematykę fal. prądu?”): usunięta lista VSI/CSI; zostało jedno zdanie, że w pracy rozważa się tylko falowniki napięcia, ze źródłem (Mohan 2003, s. 200–201).
- 2.1 („SENS”): poprawione sformułowanie „źródła zasilającego DC-link”.
- 2.1, elementy falownika („Nie dokończono opisu elementów składowych… zrobić w punktach”): wypunktowane – kondensator DC-link, łączniki z diodami zwrotnymi, gałęzie, układ sterowania, filtr wyjściowy LC.
- „Łączniki nie pobierają prądu”: zamienione na „prąd płynący do mostka przy przełączeniach”.
- „Czy obwód na pewno?”: zamienione na „w pętli o małej powierzchni”.
- „A czy tranzystor nie może przewodzić wstecznie?”: dopisane, że załączony kanał MOSFET-a przewodzi w obu kierunkach, a IGBT tylko w jednym.
- „Rzadko spotykana nazwa”: zamiast „łącznik dwukierunkowy prądowo i jednokierunkowy napięciowo” jest „przewodzi prąd w obu kierunkach, blokuje napięcie jednej polaryzacji”.
- „Gałąź łącznikowa – to nie jest standardowa nazwa”: w całej pracy „gałąź falownika”.
- „DC-link → kondensatora wejściowego”: „dołączonych do zacisków kondensatora wejściowego C_DC, czyli do bieguna dodatniego P i ujemnego N”; objaśnione oznaczenia P i N.
- „Po co to tak komplikować?”: prostszy opis funkcji przełączającej; usunięte zbędne „gdzie:” przed wzorem (2.1).
- Wzór (2.2) („Bardzo przesadnie skomplikowany wzór”): bez całki, ū_aN = D_a·U_DC, z objaśnieniem symboli.
- Czas martwy („Trochę zawile napisane”): przepisany krótkimi zdaniami; dodane objaśnienie Δū_o przy (2.3).
- 2.2 („Na czym opiera Pan takie twierdzenie?”): podstawowe topologie to półmostek, mostek i układ przeciwsobny (Mohan, podrozdz. 8-3); wyjaśnione, dlaczego pominięto układ przeciwsobny.
- „Brak wyjaśnień symboli”, „Wyjaśnić”: objaśnienia symboli przy wzorach (2.4)–(2.12); przy (2.6) wyjaśnione wartości s_a − s_b.
- „Napięcia źródła” zamiast „napięcia DC-link” (wada półmostka).
- „Źródło?” przy (2.7): dodany Mohan, podrozdz. 8-3-2-3, i odwołanie do wzoru (2.5); przy (2.7) objaśnienie symboli „gdzie:”.
- Stan zerowy („przewodzą kanały dwóch tranzystorów MOSFET – do zweryfikowania”): prąd krąży przez kanały obu załączonych tranzystorów, w jednym wstecznie. Pozostały opis mostka (stany aktywne, drogi prądu) w pierwotnej wersji (decyzja autora); w półmostku również pierwotna wersja.
- „Zamiast masy lepiej potencjał odniesienia”: poprawione w opisie sterowania tranzystorów górnych.
- Tabela 2.2 („referencyjnym”): „Sterowniki o pływającym potencjale referencyjnym”.
- Tabela 2.1: pod tabelą, obok objaśnienia s_a, s_b, dopisane „1 – łącznik załączony, 0 – łącznik wyłączony”.
- 2.3: usunięte „(modulujący)” i „dwustanowy”; „steruje stanem łączników” → „steruje łącznikami”; usunięte zdanie o trapezowym sygnale referencyjnym (jedynym źródłem była instrukcja).
- „?” przy m_a: wszędzie „współczynnik modulacji amplitudowej”, jak w tabeli 3.2.
- Obwiedziony „+”: usunięty plus przed U_DC w tekście, w tabeli 2.1 i na rysunkach.
- „Który przepuszcza” → „nie tłumi”.
- Wzory (2.11) i (2.12) („Źródło + wyjaśnić symbole”): krótkie wyprowadzenie z u_L = L·di/dt, objaśnienia symboli, źródło przy opisie (Mohan, podrozdz. 8-3-2-6).
- „Zasilacze bezprzerwowe – dziwna nazwa”: „Zasilacze awaryjne UPS (ang. Uninterruptible Power Supply)”.
- Powtórzone „mocy” w 2.4: przeredagowane zdanie końcowe.

## Terminologia (cała praca)
- „okres/częstotliwość łączeń” → „okres/częstotliwość przełączania” (rozdz. 2, 3, 4.3, tabela 3.2). „Straty łączeniowe” bez zmian.

## Rozdział 2 – rysunki
- Rys. 2.1–2.4 (obwiedzione elementy schematów):
  - normowy symbol MOSFET-a (tranzystor wzbogacany ze strzałką podłoża),
  - źródło jako okrąg ze strzałką w środku, bez strzałki na zewnątrz,
  - usunięte kropki w narożnikach przy C1 i C2, dodane brakujące w węzłach T,
  - etykiety P i N odsunięte od przewodów.
- Rys. 2.2 (b), (d) i 2.4 (c), (d): podpisy „czas martwy: przewodzi dioda …”.
- Rys. 2.4 (e), (f): stany zerowe Q1 i Q3 oraz Q2 i Q4, prąd przez kanał drugiego tranzystora.
- Rys. 2.5 i 2.6 („Trzeba podać literaturę”): źródło Mohan, podrozdz. 8-3-2-1 i 8-3-2-2.
- Nowy rys. 2.7 („Dobrze byłoby podać przebiegi, z których było liczone to FFT”): przebiegi u_o dla modulacji bipolarnej i unipolarnej (m_a = 0,8, m_f = 21), skrypt `Scripts/generuj_przebiegi_fft.py`. Widma są teraz na rys. 2.8.
- „Jeśli generowane przez AI, to należy to wpisać”: pod rysunkami rozdz. 2 „opracowanie własne z wykorzystaniem narzędzia AI (Claude, Anthropic) na podstawie […]”.

## Rozdział 3
- „Dużo pustego miejsca”: `\raggedbottom`; tabele i część rysunków `[H]` → `[htbp]`.
- 3.1 („Dziwne sformułowanie”): usunięty fragment o wskazaniu miejsc pracy.
- Tabela 3.1 („Dlaczego taka numeracja?”, „Trochę to wygląda jak opis struktury pracy”): usunięta kolumna „Realizacja / weryfikacja”; w tekście wyjaśnione oznaczenia F, B, D.
- 3.2 („Dziwne sformułowanie”): przepisane zdanie o pomiarze prądu w szynie DC-link.
- 3.3: przeredagowane zdanie o przekroczeniu granicy 50 V.
- B4 („A co ze zwrotem energii do DC-link?”): ochrona stoi przed baterią elektrolitów, więc energia z obciążenia trafia do kondensatorów, a zablokowany jest tylko prąd do zasilacza.
- B8 („masy zwykłej sondy”): „przewód odniesienia sondy połączony z przewodem ochronnym oscyloskopu”.
- 3.4: usunięte cytowanie instrukcji; D1 („W jaki sposób?”) – pomiar oscyloskopem z sondami różnicowymi i FFT; nowe wymaganie D5 – filtr wyjściowy („A filtr wyjściowy?”).
- 3.5: „filtr wejściowy” zamiast „moduł wejściowy E_IN”, „filtr wyjściowy LC” zamiast „płytka LLC”; „mikrokontroler lub układ FPGA”; „sygnały sterujące”; objaśnione OV, OC i U_OV; „potencjał odniesienia” zamiast „masa kanału”.
- „Dobrze byłoby podać numery poszczególnych układów scalonych”: w tekście UCC27511A, SN6507 (z transformatorem Würth 750319692), OPA192, TLV1842, SN74LVC2G00, ISO7720; nowa tabela 3.3.
- Rys. 3.1: bloki „Filtr wejściowy”, „Filtr wyjściowy LC”, „Mikrokontroler lub FPGA”.
- Rys. 3.2: te same nazwy; dodany przewód powrotny (−) z bocznika do zasilacza („Brakuje przewodu powrotnego”); wyjście mostka prowadzi do filtru bezpośrednio, nie przez bocznik.

## Podrozdział 4.3
- „Bardzo skomplikowana metoda doboru kondensatorów. Proszę podać literaturę”: akapit ze źródłami metody – Mohan 2012 (s. 118–119, 201–203), Vujacic i in. 2017, Vishay, Baburajan i in. 2020. Obliczenia bez zmian.
- Wzór (4.25): źródło (Vishay) sposobu sumowania składowych prądu tętnień.
- „Napięcie U_DC się skraca” → „amplituda przestaje zależeć od napięcia U_DC”.

## Bibliografia
- „Instrukcji nie umieszczamy w bibliografii”: instrukcja nie jest nigdzie cytowana; wpis został w .bib, ale nie pojawia się w spisie.
- Zamiast niej Mohan (podrozdziały/strony) i nota TI Balogh (bootstrap, izolowane zasilanie sterownika).
- Nowe pozycje: Vujacic 2017 (DOI 10.3390/en10081189), Baburajan 2020 (PDF na vbn.aau.dk), strona Vishay.

## Zmiany techniczne
- Preambuła: makro `\zrodloDC`, środowisko `conditions` na `tabularx` (długie objaśnienia zawijają się), pakiet `tabularx`, `\raggedbottom`.
- Tabela 2.3: mniejsza czcionka (wychodziła poza margines).
- `AGENTS.md`: zasady promotora (terminologia, zakaz cytowania instrukcji, dopisek o AI, symbole na schematach, brakujące numery układów).

## Do zrobienia
- Numery układów: izolatory PWM, bramka OR, komparator OV, LDO, mikrokontroler/FPGA (w kodzie `% UZUPEŁNIĆ`).
- Źródło dla modelu LC kondensatorów foliowych (4.3.3).
- Decyzja: dopisek o AI pod rys. 3.1 i 3.2.
- Obwiedzione „IN−” przy izolatorze 4 na rys. 3.2 – niejasne, czego dotyczy.
- Wprowadzenie (rozdz. 1) – na koniec, zgodnie z uwagą promotora.
