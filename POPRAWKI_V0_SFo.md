# Poprawki po uwagach promotora (PDF „Praca_Inz_FilipSzczęsny_V0_SFo”)

Zasada (ustalona z autorem 2026-12-08): punktem wyjścia jest wersja sprzed poprawek
(commit `519a0e1`). Zmieniono tylko miejsca zaznaczone przez promotora na czerwono
oraz to, o co poprosił autor. Uwagi promotora podane w cudzysłowie.

## Prośby autora
- Strona tytułowa: tytuł PL i EN, Filip Szczęsny, Elektrotechnika, dr inż. Szymon Folmer, 2027.
- Pod rysunkami wykonanymi z Claude: „opracowanie własne z wykorzystaniem narzędzia AI (Claude, Anthropic)”.
- „Okres/częstotliwość przełączania” zamiast „łączeń”.
- Nazwy płytek: „filtr wejściowy”, „filtr wyjściowy LC”.
- 4.3: metoda bez zmian, dodane tylko źródła literaturowe.
- Półmostek: pierwotny opis dróg prądu; źródła Mohan 2012 i Horowitz, Hill (Sztuka elektroniki cz. 1 i 2).
- Edycje autora w Overleafie zostają (wstęp do 2.2, „dwóch łączników”, „napięcia źródła”, skrócone zdanie o VSI).

## Strona tytułowa i wykazy
- Wykaz akronimów („To nie są akronimy z Pańskiej pracy”): akronimy z pracy zamiast pozycji z szablonu.
- Wykaz oznaczeń (obwiedziony): symbole używane w pracy.

## Rozdział 2
- Wstęp („Co to za określenie?”, „Powtórzenia”, „Proszę zastanowić się nad stylistyką”): przeredagowany.
- „Instrukcji nie umieszczamy w bibliografii”: wszystkie cytowania instrukcji zastąpione Mohanem lub usunięte (zdanie o trapezowym sygnale referencyjnym i o przekształtnikach z transformatorem w 2.3.3 – bez innego źródła).
- 2.1 („Po co wchodzimy w tematykę fal. prądu?”, „SENS”, „Literatura…?”): bez falowników prądu (zmiana autora w Overleafie).
- 2.1 („Nie dokończono opisu elementów składowych… zrobić w punktach”): elementy falownika wypunktowane; dopisane gałęzie, układ sterowania, filtr wyjściowy. Tekst kondensatorów i łączników pierwotny, poza zaznaczonymi miejscami:
  - „Łączniki nie pobierają prądu” → „prąd płynący do mostka przy przełączeniach”,
  - „A czy tranzystor nie może przewodzić wstecznie?” → kanał MOSFET-a przewodzi w obu kierunkach, IGBT w jednym,
  - „Rzadko spotykana nazwa” → „przewodzi prąd w obu kierunkach, a blokuje napięcie jednej polaryzacji”.
- „Gałąź łącznikowa – to nie jest standardowa nazwa”: „gałąź falownika” / „gałąź”.
- Gałąź: „do zacisków kondensatora wejściowego C_DC”; usunięte zbędne „gdzie:” („Po co to tak komplikować?”).
- Wzór (2.2) („Bardzo przesadnie skomplikowany wzór”): bez całki.
- Czas martwy („Trochę zawile napisane”): pierwszy akapit przepisany krótszymi zdaniami; przy (2.3) objaśnienie Δū_o.
- „Brak wyjaśnień symboli” / „Wyjaśnić”: legendy przy (2.4), (2.5), (2.6), (2.7), (2.11).
- Obwiedziony „+”: bez plusa przed U_DC w tekście, tabelach i na rysunkach.
- Mostek: stan zerowy („…przewodzą kanały dwóch tranzystorów MOSFET – do zweryfikowania”) – prąd przez kanały obu tranzystorów, w jednym wstecznie. Reszta opisu mostka pierwotna.
- Tabela 2.1: dopisane „1 – łącznik załączony, 0 – łącznik wyłączony”.
- „Źródło?” przed (2.7): Mohan, podrozdz. 8-3-2-3.
- „Zamiast masy lepiej potencjał odniesienia” (sterowanie tranzystorów górnych).
- Tabela 2.2: „referencyjnym”.
- 2.3: bez „(modulujący)” i „dwustanowy”; „steruje łącznikami”; „?” przy m_a → „współczynnik modulacji amplitudowej”.
- „Który przepuszcza” → „nie tłumi”.
- (2.11) („Źródło + wyjaśnić symbole”): Mohan, podrozdz. 8-3-2-6, i legenda.
- Rys. 2.5, 2.6 („Trzeba podać literaturę”, „Źródło literaturowe”): Mohan, podrozdz. 8-3-2-1 i 8-3-2-2.
- „Dobrze byłoby także podać przebiegi, z których było liczone to FFT”: nowy rysunek z przebiegami (skrypt `Scripts/generuj_przebiegi_fft.py`).
- „Zasilacze bezprzerwowe – dziwna nazwa”: „Zasilacze awaryjne UPS”.
- Ostatni akapit 2.4 (powtórzone „mocy”, „gałęzi łącznikowych”): „część energoelektroniczna”, „gałęzi”.
- Rysunki schematów (obwiedzione symbole): normowe symbole MOSFET-a i źródła, poprawione kropki węzłów i etykiety P, N.

## Rozdział 3
- „Dużo pustego miejsca”: `\raggedbottom`, tabele `[htbp]`.
- 3.1 („Dziwne sformułowanie”), tabela 3.1 („Dlaczego taka numeracja?”, „…jak opis struktury pracy”): bez kolumny „Realizacja / weryfikacja”, wyjaśnione oznaczenia F, B, D.
- 3.2 („Dziwne sformułowanie”): zdanie o pomiarze prądu DC-link.
- 3.3: zdanie o granicy 50 V.
- B4 („A co ze zwrotem energii do DC-link?”), B8 („masy zwykłej sondy”).
- 3.4: bez cytowania instrukcji; D1 („W jaki sposób?”); nowe D5 („A filtr wyjściowy?”).
- 3.5: „filtr wejściowy”, „filtr wyjściowy LC”, „lub układu FPGA”, „sygnały sterujące”; objaśnione U_OV, OV, OC.
- „Dobrze byłoby podać numery poszczególnych układów scalonych”: tabela układów scalonych.
- Rys. 3.1, 3.2: nowe nazwy bloków; „Brakuje przewodu powrotnego” – dodany.

## Podrozdział 4.3
- „Proszę podać literaturę, gdzie zaproponowano tę metodę”: akapit ze źródłami metody; źródło (Vishay) przy (4.25). Obliczenia bez zmian.
- „Napięcie U_DC się skraca” → „amplituda przestaje zależeć od napięcia U_DC”.

## Do zrobienia
- Numery pozostałych układów (izolatory PWM, bramka OR, komparator OV, LDO, mikrokontroler/FPGA) – `% UZUPEŁNIĆ`.
- Obwiedzione „IN−” przy izolatorze 4 na rys. 3.2 – niejasne, czego dotyczy.
- Wprowadzenie (rozdz. 1) – na koniec, zgodnie z uwagą promotora.
