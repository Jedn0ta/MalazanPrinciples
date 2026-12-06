import {readFile,writeFile,mkdir} from 'node:fs/promises';
const root=new URL('./dist/',import.meta.url);
const files={
 'three':'vendor/three.module.min.js','three/core':'vendor/three.core.min.js',
 'three/addons/controls/OrbitControls.js':'vendor/controls/OrbitControls.js',
 'three/addons/controls/TransformControls.js':'vendor/controls/TransformControls.js',
 'three/addons/loaders/GLTFLoader.js':'vendor/loaders/GLTFLoader.js',
 'three/addons/exporters/GLTFExporter.js':'vendor/exporters/GLTFExporter.js',
 'three/addons/utils/BufferGeometryUtils.js':'vendor/utils/BufferGeometryUtils.js',
 'editor/core':'core.mjs','editor/scene':'scene.mjs','editor/desktop-save':'desktop-save.mjs','editor/asset-preview':'asset-preview.mjs','editor/zip-reader':'zip-reader.mjs','editor/zip-model':'zip-model.mjs','editor/import-batch':'import-batch.mjs','editor/app':'app.js'
};
const imports={};
for(const [id,file] of Object.entries(files)){
 let source=await readFile(new URL(file,root),'utf8');
 source=source.replaceAll('./three.core.min.js','three/core').replaceAll('../utils/BufferGeometryUtils.js','three/addons/utils/BufferGeometryUtils.js').replaceAll("'./core.mjs'","'editor/core'").replaceAll("'./scene.mjs'","'editor/scene'").replaceAll("'./desktop-save.mjs'","'editor/desktop-save'").replaceAll("'./asset-preview.mjs'","'editor/asset-preview'").replaceAll("'./zip-reader.mjs'","'editor/zip-reader'").replaceAll("'./zip-model.mjs'","'editor/zip-model'").replaceAll("'./import-batch.mjs'","'editor/import-batch'");
 imports[id]='data:text/javascript;base64,'+Buffer.from(source).toString('base64');
}
const models={};for(const name of ['darujhistan','waterfront','vegetation'])models[name]=(await readFile(new URL('models/'+name+'.glb',root))).toString('base64');
let html=await readFile(new URL('index.html',root),'utf8');
html=html.replace('</head>',`<!-- Three.js r180\n${await readFile(new URL('vendor/LICENSE',root),'utf8')}\n--></head>`);
html=html.replace(/<link rel="stylesheet"[^>]+>/,`<style>${await readFile(new URL('style.css',root),'utf8')}</style>`);
html=html.replace(/<script type="importmap">[\s\S]*?<\/script>/,`<script type="importmap">${JSON.stringify({imports})}</script>`);
html=html.replace('<script type="module" src="./app.js"></script>',`<script id="embedded-models" type="application/json">${JSON.stringify(models)}</script><script type="module">import 'editor/app';</script>`);
const target=new URL('./release/',import.meta.url);await mkdir(target,{recursive:true});
await writeFile(new URL('Malaz_Editor_Darujhistan.html',target),html);
console.log(`Standalone HTML: ${(Buffer.byteLength(html)/1048576).toFixed(1)} MB; ${Object.keys(imports).length} embedded modules; ${Object.keys(models).length} GLB models.`);
