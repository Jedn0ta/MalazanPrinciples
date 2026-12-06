# Rozhodnutí této sady

## DARU-LANDMARKS-2026-12-06

**SCHVÁLENO PRO HRU — rozsah práce:** uživatel zadal přípravu umístění dříve vyjmenovaných staveb a zahájení jejich modelování. V průběhu upřesnil, že model města má využívat všechny dostupné knižní popisy ulic a prostředí.

**NÁVRH — konkrétní provedení:** první sada zahrnuje K’rulův chrám, Phoenix Inn a Hinterovu věž. Zbylé stavby a navazující bloky dostávají pracovní rezervace. Veškeré nepopsané tvary, měřítko, natočení, výšky a posuny vůči mapovým bodům zůstávají návrhem, nikoli novým kanonickým tvrzením.

**Zdrojová metoda:** zachovat odděleně textové pozorování, časový stav, původní mapový bod, transformaci a herní parcelu. Všechny deset dostupných stránkových korpusů prošly strojovým vyhledáváním; nález není automaticky potvrzený popis Darujhistanu. První lidsky čitelná revize obsahuje 37 poznámek z 30 stran. Další kandidáti čekají na kontrolu.

**Hranice první verze:** nevydávat pracovní terén za rekonstrukci čtyř úrovní města. Nevydávat vyhledávací index za úplný výpis všech relevantních pasáží. Pozdější stav baru nepřenášet do raného chrámu. Kolize a navigace hráče nejsou implementované. Žádné listy modelované jednotlivě.

**Publikace:** vlastní modely, generátory, náhledy, parafrázované poznámky, souřadnice a výsledky kontrol patří do této assetové složky. Celé knihy, naskenované mapy a textové cache se nezveřejňují. Kanonické autority ani Principles se touto sadou nemění.


## Pokračování přerušeného chatu

Při zpětném importu byla nalezena a opravena chyba natočení: objekt importovaný z GLB měl kvaternionový režim, takže původní zápis Eulerových úhlů neměnil jeho skutečnou orientaci. Integrátor nyní nastavuje režim XYZ před úhlem z plánu. Kontrola ověřuje celou výslednou transformační matici, ne pouze jednu reprezentaci rotace.

Uživatel 6. prosince 2026 zadal pokračovat v práci chatu „Doplnění vegetace a zdí“. Dochované lokální modely byly znovu zkontrolovány a doplněny. Phoenix nyní respektuje směr podkrovního sklonu z východu na západ a okna na obou koncích; celé natočení hostince vychází z této osy a neodvozuje se z pouhé mapové značky. Přesná výška a vnitřní dispozice zůstávají návrhem. Kontrola parcel používá souvislé úsečky a obrysy místo řídkých vzorků. Kontrola kombinovaného exportu zahrnuje transformace a nepřítomnost starých zástupných modelů.
