const assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
const root=path.resolve(process.argv[2],'web','node_modules');
const THREE=require(path.join(root,'three'));
for(const dim of [2,3]){
const R=require(path.join(root,'@dimforge','rapier'+dim+'d-compat'));
await R.init();
const v=(x,y,z)=>dim===3?{x,y,z}:{x,y};
const world=new R.World(v(0,-9.81,0));
world.createCollider(R.ColliderDesc.cuboid(3,.1,3).setTranslation(0,-.1,0));
const body=world.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(0,3,0));
world.createCollider(R.ColliderDesc.ball(.35),body);
let mesh=new THREE.Mesh(new THREE.SphereGeometry(.35),new THREE.MeshBasicMaterial());
for(let i=0;i<240;i++){world.step();const p=body.translation();mesh.position.set(p.x,p.y,p.z ?? 0)}
assert(Math.abs(mesh.position.y-.35)<.03,mesh.position.y);
console.log('three r'+THREE.REVISION,'rapier',dim,'world',R.version(),'y',mesh.position.y);world.free();
}
})().catch(e=>{console.error(e);process.exitCode=1})
