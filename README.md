# Malazan Principles

**Čtení bez pozdějších odhalení:** [prohlížeč podle dočtené knihy](catalog/index.html), [pravidla a současné pokrytí](work/malazan_design/production/SPOILER_POLICY.md). HTML otevřete po stažení repozitáře. Chráněná část zatím obsahuje pouze prověřený výběr; úplná redakční bible níže zůstává neomezená.

## Dvě oddělené části projektu

- **Bible a Principles:** doložené knižní podklady, interpretační pravidla a jejich audity. Začněte [indexem bible](work/malazan_design/BIBLE_INDEX.md).
- **[Hra a vlastní tvorba](game/README.md):** samostatný prostor pro návrhy, domyšlený obsah a modely. První oblast je [Darujhistan](game/cities/darujhistan/DESIGN.md) podle [knižních map](game/cities/darujhistan/MAPS.md).

Hra může čerpat z bible; herní návrhy se do bible nepřebírají jako fakta. Nový herní obsah patří do `game/`, i když navazuje na starší produkční dokumenty.

## Nově integrovaná pracovní vrstva

[Jednotný katalog postav a míst](catalog/INDEX.md) propojuje všechny položky stávajícího informačního katalogu s podklady. Pro offline čtenářský prohlížeč stáhněte repozitář a otevřete `catalog/index.html`, kde zvolíte poslední celou dočtenou knihu. Úplný editor `catalog/editor.html` i Markdown katalog obsahují spoilery všech knih. [Návod, testy a kontrola dopadu oprav](work/malazan_design/production/README.md) vysvětluje aktualizaci a hranice pokrytí.

Zdrojově ukotvená bible Malazu a pravidla pro její použití při psaní, tvorbě obrazů, modelů a hry.

## Kde začít

- [Principles](MALAZAN_PRINCIPLES.md): interpretační zásady a dohledatelnost výstupů.
- [Aktuální přehled](work/malazan_design/CURRENT_STATUS.md): poslední doložený stav a hranice tohoto ověření.
- [Index bible](work/malazan_design/BIBLE_INDEX.md): tematické autority a auditní podklady.
- [Podklad pro tvorbu](work/malazan_design/PRODUCTION_BRIEF.md): jednotná karta před vytvořením výstupu.
- [Vizuální profily](work/malazan_design/VISUAL_PROFILES.md): pohlednice, detailní 3D, RPG a starší pixelartový prototyp.

## Jak číst podklady

Interní bible a její index obsahují spoilery napříč deseti knihami. Označení knižní hranice v Markdownu samo obsah neskrývá. Před sdílením nebo generováním sestavte kartu pro konkrétní knihu a scénu; neodesílejte celý interní profil do čtenářského výstupu.

Knižní fakt, interpretace, výtvarná volba a herní adaptace mají odlišný status. Technická validace ani počet odkazů nejsou důkazem úplnosti nebo správnosti interpretace.

Repozitář nyní obsahuje dokumentaci; cesty do původního lokálního knižního korpusu a historických nástrojů nejsou automaticky dostupné na GitHubu. Zachovávejte je jako provenienci. Chybějící zdroj označte jako nedostupný, nikoli nově ověřený. Celé knihy ani textovou cache kvůli opravě těchto cest nenahrávejte.
