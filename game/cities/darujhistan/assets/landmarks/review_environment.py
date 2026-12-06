"""Persist reviewed paraphrases and model consequences, with no copied book text.
Run after index_environment.py. Review entries are human-readable adaptation notes.
"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
entries=[]
def note(book,page,target,observation,impact,state='QUEUED',period=None):
    entries.append({'evidenceId':f'ENV-{book.upper()}-{page:03}','bookId':book,'corpusPage':page,
      'reviewStatus':'PASSAGE_READ','target':target,'paraphraseCs':observation,'modelActionCs':impact,
      'implementationState':state,'periodScope':period or book,'absolutePositionEstablished':False,
      'authority':'adaptation-reference; not a new bible fact'})
note('gotm',175,'city_silhouette','Zástavba stoupá od jezerního přístaviště přes čtvrti a chrámové komplexy k vyšším sídlům a Majesty Hill. Střechy mají několik různých forem a ulice jsou silně zastíněné.','Přestavět výškovou hierarchii města a míchat ploché střechy, obloukové štíty, kuželové věže, zvonice a plošiny.')
note('gotm',175,'gas_lighting','Ve frekventovaných uličkách hoří plyn kolem pemzy v železných držácích; přívod tvoří staré měděné potrubí. Plyn přichází z podzemních prostor přes ventily.','Samostatné moduly lamp, potrubí a servisních vstupů; světlo modrozelené, přístupnost podzemí určit až podle dalších scén.')
note('gotm',176,'street_density','Hlavní komunikace a navštěvované tržní průchody mají osvětlení; mnoho úzkých křivolakých uliček zůstává ve stínu. Text přirovnává jejich šířku k malému dvoukolovému vozu.','Rozlišit hlavní ulice a tmavé vedlejší průchody; šířku nekalibrovat bez určení jednotek.')
note('gotm',176,'roof_life','Na střechách přes den schne prádlo; v noci zůstává síť šňůr.','Rozmisťovat šňůry, kotvy a prádlo podle denní varianty; nekopírovat stejné střechy.')
note('gotm',176,'darle_estate','Pod vyšším podlažím je malá zahrada, dlážděné okolí stupňovité fontány a čtyři plynové lampy.','Navrhnout zahradní stranu sídla s výškovým vztahem k balkonům.')
note('gotm',177,'darle_estate','Na zahradní fasádě jsou tři balkony, jeden ve třetím podlaží; balkon rámují vyřezávané natřené dřevěné sloupy a oblouk.','Tyto prvky zařadit do budoucího modelu D’Arleů; počet a vztah balkonů zachovat.')
note('gotm',178,'darle_estate','Balkon má glazovanou dlažbu, zábradlí a posuvné dveře s okenicemi; vyřezávané dřevo je zvětralé.','Připravit balkonový díl a čitelnou cestu mezi římsou, sloupem a zábradlím.')
note('gotm',179,'darle_estate','Sídlo je třetí od vrcholu Old K’rul’s Avenue; ulice vystupuje na první vnitřní kopec k zarostlému kruhovému prostranství s dolmeny.','Rezervace sídla a vazba na chrám; přesná trasa avenue a pořadí sousedních parcel dosud nevyřešeny.','PLACEMENT_RESERVED')
note('gotm',179,'krul_temple','Chrám stojí naproti kruhovému prostranství. Kámen je popraskaný a porostlý mechem. Čtvercová zvonice vyrůstá z vnitřního dvora; nahoře má čtyři růžové mramorové sloupy a špičatou střechu s nazelenalým bronzem.','Zvonice, otevřený dvůr, růžové podpěry a bronzová střecha zapracovány; vnější kruhové prostranství a dolmeny zbývají.','PARTLY_MODELLED')
note('gotm',181,'krul_temple','Scéna propojuje sousední střechu, nižší střechu chrámu, vnitřní stěnu, dvůr a točité schodiště zvonice.','Model obsahuje střechy kolem dvora a skutečnou spirálu schodů. Napojení sousedního domu a průchodnost vyžadují další herní kontrolu.','PARTLY_MODELLED')
note('gotm',185,'rooftop_routes','Mezi běžnými šňůrami přes ulice jsou skryté pevně kotvené dráty používané zloději.','Monkey Road řešit jako rozlišitelnou herní trasu, nikoli každou šňůru automaticky považovat za nosnou.')
note('gotm',187,'mammot_surroundings','Mammotovo okno směřuje do zanedbané zarostlé zahrady se zkrouceným stromem; scéna dále používá okno sousedního bytu a žebřík ke střešnímu otvoru.','Připravit navazující výřez zahrada–okna–chodba–střešní výlez; celoměstskou polohu zatím neurčovat.')
note('gotm',188,'phoenix_inn','Starý hostinec má špinavá okna se žlutým světlem, vstupní schody a dřevěný vývěsní štít s vybledlým ptákem ležícím na zádech.','Zapracovány schody a ptačí vývěsní štít; noční světelná varianta a opotřebení oken zbývají.','PARTLY_MODELLED')
note('gotm',189,'phoenix_inn','Ošuntělý Phoenix Inn lze sledovat ze střechy protější budovy přes ulici.','Ponechat protější střešní stanoviště a přímý pohled na vstup; současná parcela je základ.','PLACEMENT_RESERVED')
note('gotm',191,'city_tiers','Od přístavu v Gadrobi stoupá terén na východ ve čtyřech úrovních. Pět dlážděných obchodních cest prochází Marsh do Lakefront; navazují dvě sady po dvanácti branách a nejvýše stojí sídla.','Založit topologické požadavky na úrovně, rampy a brány. Dosavadní Gaussian reliéf je pouze placeholder, ještě ne plnění tohoto popisu.')
note('gotm',191,'majesty_hall','Majesty Hall leží na plochém vrcholu u křížení Old King’s Walk a View Street. Kopec obchází úzký park s písčitými cestami a starými akáciemi.','Rezervovat správní budovu spolu s parkem a křižovatkou; tvar paláce a rozměry jsou návrh.','PLACEMENT_RESERVED')
note('gotm',191,'despot_barbican','Starý nezdobený kamenný vstup u parku má praskliny a jediný mohutný překlad; jde o pozůstatek dřívějšího hradu.','Budoucí model nesmí dostat běžný zděný oblouk místo popsaného překladu. Prověřit vztah mapové značky a textové zmínky High Gallows Hill.','PLACEMENT_RESERVED')
note('gotm',239,'goldsmith_round','White Gold’s Round obíhá Hinterovu věž. Zlatnické obchody míří ven do kruhové ulice, nad nimi jsou barevné markýzy; úzké mezery vedou dovnitř areálu.','V městské scéně je první prstenec krámů s markýzami a mezerami. Jejich počet, tvary a poloměr jsou návrh.','PARTLY_MODELLED')
note('gotm',240,'hinter_tower','K věži vede zarostlá dlážděná cesta nadzvednutá kořeny křovinatých dubů. Kamenné stěny jsou plesnivé, obloukový vchod nemá dveře.','Zapracovány dveřmi neuzavřený oblouk, posunuté kameny a křovinaté stromy; kulatý půdorys věže je zatím návrh.','PARTLY_MODELLED')
note('gotm',241,'hinter_tower','Níže je zahradní terasa s bílými kamennými lavicemi v žluté trávě a pod ní bahnitý porostlý rybníček.','Zapracovány nižší terén, lavice, suchý porost a menší jezírko; rozměry a rozmístění jsou návrh.','PARTLY_MODELLED')
note('gotm',366,'lakefront_market','Pod Second Tier Wall je rušný trh v těsných ulicích; na křižovatkách se drží stáda u uvazovacích tyčí. Odečet jména St Walk je kvůli OCR nejistý.','Rezervovat tržiště při hradbě, uzly pro zvířata a provozní průchody; před pojmenováním ulice ověřit obraz strany.','PLACEMENT_RESERVED')
note('gotm',372,'phoenix_inn','Hospodská scéna potvrzuje galerii nad částí společenského prostoru.','Zapracována horní galerie a základ baru; interiér zůstává rozpracovaný.','PARTLY_MODELLED')
note('gotm',372,'quips_bar','Quipův bar na lakefrontské straně přiléhá k Second Tier Wall a má stěny z řezaného pískovce.','Při přesném usazení spojit s hradbou, nikoli ho izolovat na samotném mole.','PLACEMENT_RESERVED')
note('gotm',373,'quips_bar','Bar se naklání směrem ke hradbě; sousední chatrče používají vyplavené dřevo a lodní prkna. V ulici se obsluhují měděné ventily plynových lamp.','Připravit křivý bar, chatrče a úzký pruh mezi ulicí a hradbou.','PLACEMENT_RESERVED')
note('gotm',406,'harbour_warehouses','Scéna mezi sklady zmiňuje skladový dvůr a blízkou dvoupodlažní clearing house.','Obchodní část modelovat jako soubor dvorů a provozních budov; konkrétní parcela není doložena.','PLACEMENT_RESERVED')
note('gotm',532,'phoenix_inn','Podkroví je dlouhé a úzké, strop stoupá od východní k západní stěně; okna jsou na koncích místnosti.','Přidána podkrovní hmota se šikmou střechou. Přesná světová orientace a koncová okna jsou ještě k doladění.','PARTLY_MODELLED')
note('gotm',667,'baruk_estate','K zahradnímu vstupu lze přistoupit odbočením do uličky a překonáním zdi.','Budoucí model oddělí hlavní vstup, boční uličku a zahradní zeď.','PLACEMENT_RESERVED')
note('moi',1157,'krul_temple','Pozdější kniha už popisuje otevření baru v někdejším chrámovém prostoru, s velkou hlavní místností a ohništěm.','Zavést samostatnou pozdější provozní variantu; nemíchat barový stav do raného opuštěného chrámu.')
note('tth',35,'krul_temple','Bar má zadní úzký vstup; popsaná cesta používá více ulic a průchody zdmi.','Zadní provozní vstup a trasu evidovat pro pozdější variantu baru.')
note('tth',36,'tier_passages','Cesta od lakefrontského tržiště vede průchodem Second Tier Wall a dále tunelem Third Tier Wall.','Zachovat propojení průchodů jako topologickou vazbu, absolutní souřadnice zatím neurčovat.')
note('tth',341,'two_ox_outskirts','Od Two-Ox Gate vede vyvýšená dlážděná cesta kolem chudinského předměstí k okolním kopcům.','Předměstí doplnit zvednutou cestou a chatrčemi; nejde o bezprostřední mořské pobřeží.')
note('tth',342,'brownrun_bay','Za Brownrun Bay jsou znečištěné mělčiny; u hlavní cesty stojí i chatrče na kůlech s úzkými bočními uličkami.','Samostatná varianta okraje města: mělká voda, bahno, kůly a nepravidelná zástavba.')
note('tth',352,'lakefront_route','Popis vede od chrámové oblasti do Lakefront, podél Second Tier Wall a směrem ke Gadrobi; vůz stojí v úzké svažité ulici.','Propojit zóny podle pořadí a prověřit dostatečné místo pro vůz; délky nejsou určeny.')
note('tth',1016,'twisty_alley_route','Úniková cesta propojuje ulici, uličku, porušený plot, úzký dvůr, králíkárny, další plot, Twisty Alley, blátivý průchod a Purse Street.','Uložit pořadí průchodů jako místní blok pro další modelování; nevymýšlet polohu na celoměstské mapě.')
note('tth',1025,'drainage','Dialog o kovárně rozlišuje běžný a průmyslový odtok vedle sebe; jde o výrok městské stráže v konfliktní situaci.','Podnět pro servisní geometrii, nikoli automatický důkaz jednotné kanalizace celého města. Vyžaduje další ověření.')
note('tth',1249,'vidikas_estate','Sídlo Vidikas má skromnější stavební podobu s gadrobijskými prvky a čtvercovou nárožní věží.','Uložit pro samostatné sídlo Vidikas; tento popis NEPATŘÍ Hinterově věži.')
note('tth',1250,'vidikas_estate','Pokračování popisu pokrývá tři ze čtyř stěn věže popínavým porostem ze zahrady a zmiňuje obdobné stavby ve Gadrobi a východních kopcích.','Připravit třístranný porost pro tuto stavební rodinu; nepřenášet identitu sídla na D’Arleovo bez dalšího důkazu.')

for entry in entries:
    if entry['evidenceId']=='ENV-GOTM-532' and entry['target']=='phoenix_inn':
        entry['modelActionCs']='Podkroví má sklon stoupající k západu a okna na obou krátkých koncích; severní osa osazení je zachována. Rozměry a dispozice zůstávají návrhem, otvory oken jsou zatím pouze povrchový detail.'
    if entry['evidenceId']=='ENV-GOTM-239' and entry['target']=='goldsmith_round':
        entry['modelActionCs']='V městské scéně jsou tři zlatnické krámy s markýzami a mezerami. Úplný prstenec a kruhová ulice zatím chybí; jejich doplnění vyžaduje úpravu bloku. Počet, tvary a poloměr jsou návrh.'

doc={'schemaVersion':1,'status':'reviewed-reference-not-canon','entries':entries,
 'coverage':'First reviewed batch. Discovery spans ten supplied corpora; unreviewed candidates must not drive geometry automatically.',
 'pageConvention':'Corpus page field; not guaranteed printed pagination. See source hashes in environment-candidates.json.',
 'rules':['Every new city feature must cite evidence IDs or explicitly state NAVRH.',
          'Spatial relation, material, shape, state, time and absolute coordinates are separate claims.',
          'Later-book states require a period-specific variant; do not silently overwrite an earlier state.',
          'No novels, scans or full extracted text are published.',
          'Uncertain OCR names require checking the original page image before placement labels.']}
(ROOT/'environment-reviewed.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
index=json.loads((ROOT/'environment-candidates.json').read_text(encoding='utf-8'))
ids={e['evidenceId'] for e in entries}
for row in index['candidates']:
    if row['id'] in ids:row['reviewStatus']='PASSAGE_READ';row['locationConfirmed']=True
index['reviewedPages']=len(ids)
(ROOT/'environment-candidates.json').write_text(json.dumps(index,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
print('Reviewed entries:',len(entries),'unique source pages:',len(ids))
