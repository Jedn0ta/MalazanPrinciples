export const FORMAT='malaz-map-project';
export const VERSION=1;
export const LAYERS=['Budovy','Dominanty','Nábřeží','Vegetace','Cesty a zdi','Terén a voda','Vlastní'];
export class History {
 constructor(changed=()=>{}){this.undoStack=[];this.redoStack=[];this.changed=changed;}
 execute(command){command.redo();this.record(command);}
 record(command){this.undoStack.push(command);if(this.undoStack.length>100)this.undoStack.shift();this.redoStack=[];this.changed();}
 undo(){const c=this.undoStack.pop();if(!c)return;c.undo();this.redoStack.push(c);this.changed();}
 redo(){const c=this.redoStack.pop();if(!c)return;c.redo();this.undoStack.push(c);this.changed();}
 clear(){this.undoStack=[];this.redoStack=[];}
}
export function inferLayer(name){
 if(/terrain|water$|island/i.test(name))return 'Terén a voda';
 if(/^DEN|warehouse/i.test(name))return 'Budovy';
 if(/^HAR|quay|pier|rowboat|waterfront/i.test(name))return 'Nábřeží';
 if(/tree|bush|ivy|vegetation|planter|ground_/i.test(name))return 'Vegetace';
 if(/krul|phoenix|hinter|landmark|estate|temple|belfry/i.test(name))return 'Dominanty';
 if(/MAP|street|alley|retaining|wall|ramp|road/i.test(name))return 'Cesty a zdi';
 return 'Vlastní';
}
export function transformState(object){return {position:object.position.toArray(),quaternion:object.quaternion.toArray(),scale:object.scale.toArray()};}
export function applyTransform(object,state){object.position.fromArray(state.position);object.quaternion.fromArray(state.quaternion);object.scale.fromArray(state.scale);object.updateMatrixWorld(true);}
export function validateDocument(doc){
 if(!doc||doc.format!==FORMAT||doc.version!==VERSION)throw new Error('Tento soubor není podporovaný projekt Malaz (.malaz).');
 if(!doc.scene?.object||!Array.isArray(doc.scene.object.children))throw new Error('Projekt neobsahuje platnou scénu.');
 const children=doc.scene.object.children;
 if(!children.some(c=>c.name==='World')||!children.some(c=>c.name==='AssetLibrary'))throw new Error('V projektu chybí město nebo knihovna.');
 const ids=new Set();let count=0;
 const visit=o=>{
  if(++count>200000)throw new Error('Projekt překračuje limit 200 000 uzlů.');
  if(typeof o.uuid!=='string'||ids.has(o.uuid))throw new Error('Projekt obsahuje neplatné identifikátory.');ids.add(o.uuid);
  for(const key of ['matrix','position','rotation','quaternion','scale'])if(o[key]&&(!Array.isArray(o[key])||!o[key].every(Number.isFinite)))throw new Error('Projekt obsahuje neplatné souřadnice.');
  (o.children||[]).forEach(visit);
 };visit(doc.scene.object);
 return doc;
}
export function numberValue(value,kind){const n=Number(value);if(value===''||!Number.isFinite(n)||Math.abs(n)>1e8||(kind==='scale'&&n<0.001))throw new Error('Zadej platné číslo; velikost musí být kladná.');return n;}
