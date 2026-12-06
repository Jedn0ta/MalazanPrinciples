# Mapové podklady Darujhistanu

**Registr pro herní model. Pozorování mapy není hotový geometrický přepis.** Kontrola: 6. prosince 2026.

## MAP-TTH-DARU-01 — nalezený podklad

| Pole | Hodnota |
| --- | --- |
| Kniha | Steven Erikson, *Toll the Hounds* |
| Název mapy | Darujhistan |
| Použitý exemplář | Projektové PDF knihy Malazan 08 – Toll the Hounds. |
| Strana | 6. fyzická strana PDF, číslováno od 1; číslo tištěné strany neurčeno. |
| SHA-256 PDF | `df3fddd395dea74da27f0c37aa57273f1f633ad6c80f1da21f21d2d92d1d7876` |
| Edice / vydavatel mapy | Bibliograficky dosud neověřeno; název lokálního souboru nestačí. |
| Způsob kontroly | Přímé vizuální čtení celé strany, rendery s delší stranou 1300 a 2100 px. |
| Stav | Částečný přepis čitelných linií a orientačních bodů; metrická kalibrace otevřená. |

Pátá strana téhož PDF obsahuje jinou mapu, **Black Coral & Environs**. Nepoužívat ji jako půdorys Darujhistanu. V prohlédnutém začátku dostupného GotM jsou na stranách 1–2 obálky a na straně 3 začíná prolog; mapu Darujhistanu z tohoto vydání zatím nemáme ověřenou. To není tvrzení, že mapa neexistuje v jiných vydáních.

## Co bylo skutečně přečteno

- Název Darujhistan, Lake Azur a Daru Bay; město obklopuje záliv.
- Vyobrazení pobřeží, obvodového opevnění, ulic a čtvrtí, s očíslovanými místy 1–13.
- Šest čitelných značek v počátečním registru: 4 Phoenix Inn, 6 Majesty Hill, 8 K'rul's Hill, 10 High Gallows Hill, 11 Baruk's Estate a 13 Hinter's Tower.
- Severka je šikmá: její označený sever směřuje na stránce nahoru doprava. Horní hrana stránky tedy není sever.
- Měřítková lišta má čitelné značky `0`, `½`, `1m`. Význam zkratky jednotky není v tomto průchodu ověřen; nepřevádět automaticky na metry ani na míle.
- Tmavá vazba zakrývá pás uprostřed mapy. Některé spojnice a nápisy nelze z tohoto skenu bezpečně přečíst. Také sken může být u vazby geometricky deformovaný.

## Souřadnice prvního přepisu

[control-points.json](maps/control-points.json) uchovává přibližné středy šesti očíslovaných značek ve **stránkovém** systému: levý horní roh `(0,0)`, x doprava, y dolů. Referenční render má 1623 × 2100 px. Souřadnice jsou ručně odečtené, odhadovaná nejistota kliknutí ±8 px; nejde o statisticky ověřenou chybu. Nezahrnuje nepřesnost původní mapy ani deformaci skenu. Body se vztahují k celé stránce, nikoli k automaticky oříznutému obrázku.

Tyto body pomohou identifikovat tentýž podklad a zkontrolovat orientaci. Nejsou parcelami ani přesnými středovými body staveb. Navazující [přepis čitelných linií](maps/trace-tth-page06.json) přidává pobřeží, molo, hradby a vybrané cesty. [Plán a model](city-foundation/README.md) ukazují jejich přibližnou orientaci po srovnání severky. V první revizi obsahoval model tři pracovní spojky. Ve druhé revizi je nahradil přepis mapy bez vazby.

## MAP-DARU-ONLINE-02 — stejná kresba bez vazby

- [Malazan Maps](https://www.malazanmaps.com/map/darujhistan/) zpřístupňuje úplný obrázek 2103 × 1578 px. Rozvržení a číslované značky byly porovnány s knižním skenem a [ukázkou vydavatele](https://cdn.penguin.co.uk/dam-assets/books/9780553824469/9780553824469-sample.pdf#page=13).
- [Doplňkový přepis](maps/trace-darujhistan-online.json) uchovává devět nových linií, sedm dalších očíslovaných míst a čitelný název Two-Ox Gate. Ruční registrace navazuje na existující souřadnice modelu. Metoda, odečty a otisk obrazu jsou součástí souboru.
- Střed zálivu, Second Tier Way a jižní hradba ve druhé revizi vycházejí z tohoto přepisu. Hradba ponechává zakreslené otevření jižní brány. Zástavba a rozměry jsou stále návrhové.

## Postup doplnění

1. Identifikovat vydání, autora mapy, význam měřítka a dostupnost nezakrytého protějšku. Nový sken dostane vlastní ID a otisk; původní zdroj se nepřepíše.
2. Přepsat všechny čitelné popisky; nejisté zápisy uložit jako nejisté, nehádat jejich pravopis.
3. Rozdělit geometrii na čitelné segmenty a zakryté části. Obkreslit břeh, hradby, vstupy a hlavní cesty; uchovat nezměněný přepis zvlášť od herních úprav.
4. Kalibrovat orientaci a měřítko. Zapsat přesné koncové body měřítkové lišty, její potvrzenou jednotku a transformaci do modelu. Po otočení má sever směřovat k +Y modelu, výška je Z.
5. Porovnat další knižní mapy a textové scény pro zvolené období. Rozpory evidovat, ne zprůměrovat.

Zpřístupnění jiného vydání může zlepšit střed mapy, ale neblokuje přepis čitelných částí tohoto podkladu. Sken ani celé knihy se nezveřejňují; do `game/` patří vlastní pracovní data a odvozené modely s proveniencí.
