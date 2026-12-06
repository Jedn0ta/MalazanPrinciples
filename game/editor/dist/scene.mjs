import * as THREE from 'three';
import {inferLayer,transformState} from './core.mjs';
export function classify(object){
 const meta=object.userData,name=object.name.replaceAll('_',' ');
 if(meta.building_id||meta.harbour_warehouse_id||meta.slum_id||/^CITY-M\d+-|^SLUM-/i.test(name))return 'Budovy';
 if(meta.landmark_id)return 'Dominanty';
 if(/tree|bush|ivy|vegetation|planter|ground (?:green|dry|moss)/i.test(name))return 'Vegetace';
 if(/irregular cut sides/i.test(name))return 'Terén a voda';
 if(/^GATE-|^FORT |^ACCESS |^PARK .*paths/i.test(name))return 'Cesty a zdi';
 return inferLayer(name);
}
// Recenter the editing pivot without changing any source vertex or world position.
export function wrapObject(object,layer){
 object.updateMatrixWorld(true);
 const box=new THREE.Box3().setFromObject(object);
 const pivot=box.isEmpty()?new THREE.Vector3():new THREE.Vector3((box.min.x+box.max.x)/2,box.min.y,(box.min.z+box.max.z)/2);
 const sourceTransform=transformState(object),rotation=object.quaternion.clone();
 const wrapper=new THREE.Group();wrapper.name=object.name||'Objekt';wrapper.position.copy(pivot);wrapper.quaternion.copy(rotation);
 // Source GLBs may contain rounded, slightly non-unit quaternions. Use the actual
 // inverse rotation matrix, not a quaternion conjugate, to preserve world positions.
 object.position.sub(pivot).applyMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(rotation).invert());object.quaternion.identity();wrapper.add(object);
 wrapper.userData.editor={layer:layer||classify(object),visible:true,locked:false,sourceName:object.name,sourceTransform};
 wrapper.updateMatrixWorld(true);return wrapper;
}
export function cityObjects(gltf){
 const objects=[...gltf.scene.children].filter(o=>!o.isLight&&!o.isCamera);const group=new THREE.Group();
 for(const object of objects){if(object.isBone)continue;const wrapper=wrapObject(object);if(wrapper.userData.editor.layer==='Terén a voda')wrapper.userData.editor.locked=true;group.add(wrapper);}
 return group;
}
export function checkGLTF(gltf){let skinned=false;gltf.scene.traverse(o=>{if(o.isSkinnedMesh)skinned=true;});if(skinned||gltf.animations.length)throw new Error('Verze 0.1 podporuje statické modely. Tento GLB obsahuje kostru nebo animace; nejdřív exportuj statickou variantu.');}
