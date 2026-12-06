/* This page never loads the all-book editor dataset. */
const $=id=>document.getElementById(id);
const bookOrder=['gotm','dhg','moi','hoc','mt','bh','rg','tth','dod','tcg'];
let cards=[],generation=0,activeBook='';
function node(tag,text){const n=document.createElement(tag);n.textContent=text;return n;}
function clearView(){
 generation++;cards=[];activeBook='';delete window.MALAZ_READER_PACK;
 $('list').replaceChildren();$('detail').replaceChildren();$('count').textContent='';
 $('search').value='';$('workspace').hidden=true;$('source-export').hidden=true;$('source-export').removeAttribute('href');
}
function renderCard(){
 let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{id='';}
 const c=cards.find(c=>c.id===id);
 // The same neutral response covers an unknown, retired or not-yet-visible link.
 if(!c){$('detail').replaceChildren(node('p','Vyberte záznam z dostupných výsledků.'));return;}
 const refs=[...new Set(c.refs.map(r=>r.book.toUpperCase()+' · s. '+r.page))].join('; ');
 $('detail').replaceChildren(node('h2',c.category),node('p',c.text),node('p','Doklady v knihách: '+refs),node('small','Stránky označují indexy stran v používaných PDF vydáních; v jiném vydání se mohou lišit.'));
}
function renderList(){
 const q=$('search').value.toLocaleLowerCase();
 const matches=cards.filter(c=>(c.category+' '+c.text).toLocaleLowerCase().includes(q));
 $('count').textContent=matches.length+' dostupných záznamů pro zvolenou hranici';
 $('list').replaceChildren(...matches.map(c=>{const a=node('a',c.text.slice(0,100)+(c.text.length>100?'…':''));a.href='#'+c.id;return a;}));
}
$('book').onchange=()=>{clearView();$('status').textContent='Potvrďte cílovou knihu příběhu.';};
$('load').onclick=()=>{
 clearView();const book=$('book').value,request=generation;
 if(!bookOrder.includes(book)){$('status').textContent='Nejprve vyberte cílovou knihu příběhu.';return;}
 $('status').textContent='Načítám záznamy…';
 const script=document.createElement('script');script.src='reader/'+book+'.js';
 script.onload=()=>{
  const pack=window.MALAZ_READER_PACK;delete window.MALAZ_READER_PACK;script.remove();
  if(request!==generation)return;
  if(pack?.book!==book||!Array.isArray(pack.cards)){$('status').textContent='Záznamy se nepodařilo načíst. Zkuste to znovu.';return;}
  cards=pack.cards;activeBook=book;$('workspace').hidden=false;$('source-export').href='book-sources/'+book+'.json';$('source-export').download=book+'-sources.json';$('source-export').hidden=false;
  $('status').textContent='Podklady pro příběh podle knihy: '+$('book').selectedOptions[0].textContent+'.';
  renderList();renderCard();
 };
 script.onerror=()=>{script.remove();if(request===generation){clearView();$('status').textContent='Záznamy se nepodařilo načíst. Zkuste to znovu.';}};
 document.head.append(script);
};
$('search').oninput=renderList;
window.addEventListener('hashchange',()=>{if(activeBook)renderCard();});
// Restored pages must not resurrect a previous, higher spoiler boundary.
window.addEventListener('pageshow',event=>{if(event.persisted){clearView();$('book').value='';$('status').textContent='Vyberte cílovou knihu příběhu.';}});
