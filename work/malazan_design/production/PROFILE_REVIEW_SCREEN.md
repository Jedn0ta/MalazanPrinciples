# Screening dalších profilů po revizi B74/B75

6. prosince 2026. **Jde o výběr kandidátů k četbě, nikoli o seznam prokázaných chyb.**

Nástroj `node tools/audit-profile-review-candidates.mjs` prošel 409 profilových oddílů v 82 dávkách tier-3. U 314 našel alespoň jednu ze dvou formulací: neznámé údaje bez výslovného vymezení rozsahu prověrky, nebo závěr o osudu omezený na první výňatek. Z těchto oddílů je 289 v dávkách označených jako uzavřené. Uzavírací štítek proto není dostatečný důvod vyřadit profil z další revize. Počty zahrnují historické profilové oddíly, nikoli nové nezávislé identity.

[Strojový výsledek](profile-review-candidates.json) u každého kandidáta uvádí důvod, původní dávku a zdrojové odkazy. Některé nálezy mohou být oprávněným omezením profilu nebo falešně pozitivním výsledkem; automatická kontrola nemění kanonická tvrzení ani stavy úkolů.

## Další postup

1. Pokračovat otevřenou [B76](../character_tier3_profile_batch_76.md), potom B77–B82. Nezvyšovat počet dokončených životopisů jen podle existence polí.
2. Následně procházet kandidáty ze starších uzavřených dávek podle závažnosti: identita, smrt/přežití, záměna nositele vlastnosti, vzhled a časový stav.
3. U každého kandidáta dočíst konec scény a prověřit relevantní pozdější výskyty. Rozlišit přímý děj, promluvu, domněnku postavy a redakční závěr. „Nenalezeno v této scéně“ nepřepisovat jako „v knihách neznámé“.
4. Opravit autoritativní profil, případně census, a výslovnou prioritu profilu v katalogu. Přidat rozsah, zdrojové otisky a kontrolu návazností. Identitu slučovat jen na základě kontextu, nikoli podobnosti jmen.

## Co tento průchod skutečně opravil

- B75: individuální portrét a pozdější rozhodnutí Thenika; Theradasův zjizvený obličej, jednání a doloženou smrt; jednotnou identitu Thom/Thorn Tissy; Thuruleovu porážku, zranění, léčení a příbuzenský kontext.
- B74: oddělení Tarkulfa od machinací jeho podřízených; Tavosův doložený Meanas a časový sled zranění/přesunu/smrti; Temperovy skutečné pozdější scény a výzbroj; Mhybino spící tělo a stav ve snovém světě.

Tyto opravy vycházejí z [92 přečtených stran a dvou vizuálních kontrol PDF](b74-b75-evidence-review.json). Neopravují automaticky zbývajících 314 kandidátů. Počty a stav generovaných karet se vedou v aktuálním manifestu katalogu.
