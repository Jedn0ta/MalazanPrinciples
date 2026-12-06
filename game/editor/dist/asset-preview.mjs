import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';

// Every preview owns its transforms and shadow flags, but shares the source
// geometry and materials. Never dispose or modify those shared resources here.
export function preparePreview(template) {
 const model=template.clone(true);model.visible=true;
 const original=new THREE.Box3().setFromObject(model);
 if(original.isEmpty())throw new Error('Model nemá viditelnou geometrii.');
 const size=original.getSize(new THREE.Vector3()),center=original.getCenter(new THREE.Vector3());
 const scale=2/Math.max(size.x,size.y,size.z,.000001);
 const root=new THREE.Group();root.add(model);root.scale.setScalar(scale);
 root.position.set(-center.x*scale,-original.min.y*scale,-center.z*scale);
 model.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;}});
 root.updateMatrixWorld(true);
 return {root,size,bounds:new THREE.Box3().setFromObject(root)};
}

export function fitPreviewCamera(camera,bounds,aspect,view='iso') {
 const center=bounds.getCenter(new THREE.Vector3());
 const direction={iso:[1,.8,1.35],front:[0,.08,1],side:[1,.08,0],top:[0,1,0]}[view]||[1,.8,1.35];
 camera.up.set(...(view==='top'?[0,0,-1]:[0,1,0]));
 camera.position.copy(center).add(new THREE.Vector3(...direction).normalize().multiplyScalar(8));
 camera.lookAt(center);camera.zoom=1;camera.near=.01;camera.far=30;camera.updateMatrixWorld(true);
 let half=0;
 for(const x of [bounds.min.x,bounds.max.x])for(const y of [bounds.min.y,bounds.max.y])for(const z of [bounds.min.z,bounds.max.z]){
  const p=new THREE.Vector3(x,y,z).applyMatrix4(camera.matrixWorldInverse);
  half=Math.max(half,Math.abs(p.y),Math.abs(p.x)/Math.max(aspect,.1));
 }
 half=Math.max(half*1.14,.04);
 camera.left=-half*aspect;camera.right=half*aspect;camera.top=half;camera.bottom=-half;
 camera.updateProjectionMatrix();return center;
}

export class AssetPreview {
 constructor() {
  this.scene=new THREE.Scene();this.scene.background=new THREE.Color('#263a45');
  this.scene.add(new THREE.HemisphereLight(0xe4f0ff,0x69716b,1.7));
  this.sun=new THREE.DirectionalLight(0xfff1dc,2.4);this.sun.position.set(-3,6,5);this.sun.castShadow=true;
  Object.assign(this.sun.shadow.camera,{left:-3,right:3,top:3,bottom:-3,near:.1,far:16});
  this.sun.shadow.mapSize.set(1024,1024);this.sun.shadow.bias=-.00015;this.sun.shadow.normalBias=.012;
  this.sun.target.position.set(0,.5,0);this.scene.add(this.sun,this.sun.target);
  const rim=new THREE.DirectionalLight(0xb8daef,1);rim.position.set(3,3,-4);this.scene.add(rim);
  this.floor=new THREE.Mesh(new THREE.PlaneGeometry(200,200),new THREE.MeshStandardMaterial({color:0x263a45,roughness:1}));
  this.floor.rotation.x=-Math.PI/2;this.floor.position.y=-.008;this.floor.receiveShadow=true;this.scene.add(this.floor);
  this.camera=new THREE.OrthographicCamera(-1,1,1,-1,.01,30);
  this.renderer=new THREE.WebGLRenderer({antialias:true});
  this.renderer.outputColorSpace=THREE.SRGBColorSpace;
  this.renderer.toneMapping=THREE.ACESFilmicToneMapping;this.renderer.toneMappingExposure=1;
  this.renderer.shadowMap.enabled=true;this.renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  this.renderer.domElement.setAttribute('aria-label','Interaktivní 3D náhled assetu');
  this.renderer.domElement.setAttribute('role','img');
  this.controls=new OrbitControls(this.camera,this.renderer.domElement);
  this.controls.enableDamping=false;this.controls.enablePan=false;
  this.controls.minZoom=.35;this.controls.maxZoom=6;this.controls.maxPolarAngle=Math.PI*.49;
  this.controls.addEventListener('change',()=>this.render());
  this.cache=new Map();this.current=null;this.view='iso';this.aspect=4/3;
 }
 setModel(template) {
  if(this.current)this.scene.remove(this.current.root);
  this.current=preparePreview(template);this.scene.add(this.current.root);
  return this.current;
 }
 fit(view='iso') {
  if(!this.current)return;
  this.view=view;
  this.controls.target.copy(fitPreviewCamera(this.camera,this.current.bounds,this.aspect,view));
  this.controls.update();this.render();
 }
 render(){if(this.current)this.renderer.render(this.scene,this.camera);}
 cachedThumbnail(template){
  const image=this.cache.get(template);
  if(image){this.cache.delete(template);this.cache.set(template,image);}
  return image;
 }
 thumbnail(template) {
  const cached=this.cachedThumbnail(template);if(cached)return cached;
  this.controls.enabled=false;this.setModel(template);
  this.renderer.setPixelRatio(1);this.renderer.setSize(384,288,false);this.aspect=4/3;this.fit();
  const image=this.renderer.domElement.toDataURL('image/png');
  this.cache.set(template,image);
  if(this.cache.size>256)this.cache.delete(this.cache.keys().next().value);
  this.clear();return image;
 }
 open(template,container) {
  this.controls.enabled=true;this.setModel(template);container.append(this.renderer.domElement);
  this.renderer.setPixelRatio(Math.min(globalThis.devicePixelRatio||1,2));
  this.resize(container);this.fit();
 }
 resize(container) {
  const width=container.clientWidth,height=container.clientHeight;if(!width||!height)return;
  this.aspect=width/height;this.renderer.setSize(width,height,false);
  // Keep the user's orbit and zoom when resizing the dialog.
  const half=(this.camera.top-this.camera.bottom)/2;
  this.camera.left=-half*this.aspect;this.camera.right=half*this.aspect;this.camera.updateProjectionMatrix();this.render();
 }
 clear(){if(this.current)this.scene.remove(this.current.root);this.current=null;this.controls.enabled=false;}
 close(){this.clear();this.renderer.domElement.remove();}
}
