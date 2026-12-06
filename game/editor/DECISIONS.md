# Rozhodnutí editoru

- 2026-12-06 — SCHVÁLENO PRO HRU: uživatel požaduje editor pro načtení Darúdžhistánu, přidávání konkrétních assetů, volné posouvání, otáčení, změnu velikosti a další rozšiřování. Rozsah první verze: statické objekty a přenosný projekt.
- NAVRH: browserová implementace, lokální formát `.malaz`, Three.js r180, automatická místní záloha a členění do sedmi editačních vrstev. Zařazení do vrstev podle názvů modelů je praktický filtr, nikoli knižní tvrzení.
- Původní mapový přepis a generátory města se nemění. Změny uložené v editoru jsou samostatná herní adaptace. Zdrojová metadata se zachovávají v původních dětských uzlech; editované umístění je uloženo v obalových uzlech.
- 2026-12-06 — SCHVÁLENO PRO HRU: uživatel požaduje především spustitelnou aplikaci. Verze 0.2 přidává nativní Windows EXE s WebView2, přibalenými modely, systémovým dialogem uložení a kontrolou neuložených změn při zavírání. Nevyžaduje Node.js ani spuštění serveru. Jde o přenosný ZIP, nikoli systémový instalátor.
- 2026-12-06 — SCHVÁLENO PRO HRU: uživatel požaduje lepší náhledy assetů. Verze 0.3 opravuje smršťování a ořezávání karet, přidává větší náhledy se stínem a samostatný 3D prohlížeč. Náhled a vložení mají oddělená tlačítka. Modely města a uložený formát projektu se nemění.
- 2026-12-06 — SCHVÁLENO PRO HRU: uživatel žádá import ZIPu s modelem, konkrétně Darujhistan_Medina_v2.zip. Verze 0.4 přidává výběr hlavního města nebo sady assetů ze ZIPu a načítání relativních glTF zdrojů. Používá úplný vizuální GLB. Zdrojový ZIP ani jeho modely se neupravují.
