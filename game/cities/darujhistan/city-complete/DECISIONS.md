# Rozhodnutí — exteriér města v1

**HRA / ADAPTACE — 6. prosince 2026**

- SCHVÁLENO PRO HRU: pokračovat a dokončit model města podle zadání uživatele; zachovat nepravidelný břeh, libovolné natočení staveb, vícepatrovou zástavbu a dodání na větvi `assets/darujhistan-city`. Souhlas se zveřejněním modelu a generátorů byl udělen v předchozí práci.
- NAVRH: konkrétní parcely, rozměry domů, dekorace, parkové kompozice a umístění bran. Body mapy nejsou přesné půdorysy a návrhové jednotky nejsou ověřené metry.
- NAVRH: dosavadní pravidelná parcelace se v nové scéně nahrazuje 279 nepravidelnými oblastmi a doplňkovou uliční zástavbou. Původní modely se nemažou.
- NAVRH: celoměstský exteriér je samostatná dodávka. Interiéry, herní systémy a simulace jsou další části hry; jejich dokončení se touto scénou netvrdí.
- Zdrojový rozsah: existující mapová pozorování a poznámky `city-density/source-evidence.json`, `assets/landmarks/environment-reviewed.json`. Nové mapové ani knižní důkazy se tímto úkolem nepřidávají.
- Otevřený bod: přesná topologie všech bran. Vnitřní navržené hradby ponechávají také zachované mapové ulice; 24 modelovaných bran samo o sobě není ověření úplné knižní topologie.
- Ověření: porovnání původních mapových linií a kotev, nulové průniky parcel domů a skladů, nezávislý import obou GLB, kontrola transformací a povrchů ulic. Výsledek obsahuje `validation-report.json`.


## Navázání a změna orientace — 6. prosince 2026

Uživatel upozornil na dojem jednotného natočení domů. Byla potvrzena převaha dvou kolmých směrů způsobená původní posunutou pravoúhlou sítí. Nová revize medina-map-frontage-2 používá nepravidelně rozmístěné středy bloků bez preferovaných os a přednostně osazuje ulice z mapy. Původní mapové linie zůstávají totožné; jednotlivé parcely a doplněné uličky jsou nadále návrh. Nová ID CITY-M2 oddělují novou parcelaci od starých editací.

Aktuální počty a kontroly jsou v build-report.json, validation-report.json a orientation-report.json. Přízemní sklady, nižší varianty mediny, střechy se zachovanými podpěrami a prostorové načítání byly integrovány do této sestavy.
