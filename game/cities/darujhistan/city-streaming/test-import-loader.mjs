// Test-only import resolver: point MALAZ_THREE_VENDOR to the editor's vendored
// Three.js directory. It does not install or download any dependencies.
import {pathToFileURL} from 'node:url';
import path from 'node:path';
export async function resolve(specifier,context,next){
 if(specifier==='three')return {url:pathToFileURL(path.join(process.env.MALAZ_THREE_VENDOR,'three.module.min.js')).href,shortCircuit:true};
 if(specifier==='three/addons/loaders/GLTFLoader.js')return {url:pathToFileURL(path.join(process.env.MALAZ_THREE_VENDOR,'loaders/GLTFLoader.js')).href,shortCircuit:true};
 return next(specifier,context);
}
