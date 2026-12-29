"""Run in Blender. Report the active plugin and inspect scene groups without saving."""
import addon_utils
import bpy
import json
import os
from pathlib import Path
import sys

def inspect():
    m=sys.modules.get("dynamic_bones")
    expected=Path(os.environ["BLENDER_USER_SCRIPTS"])/"addons/dynamic_bones/__init__.py"
    if not m or not expected.samefile(m.__file__) or addon_utils.check("dynamic_bones")!=(True, True):
        raise RuntimeError("Dynamic Bones is not enabled from the expected local profile")
    if m.bl_info["version"]!=(1,12,0) or not hasattr(bpy.types,"DB_PT_main") or not hasattr(bpy.types.Scene,"dynamic_bones"):
        raise RuntimeError("Expected Dynamic Bones 1.12.0 and its registered panel")
    scene=bpy.context.scene
    db=scene.dynamic_bones
    groups=[]
    for g in db.groups:
        bones=[b.name for b in g.bones]
        ad=g.rig.animation_data if g.rig else None
        check=None
        if g.baked:
            from dynamic_bones.bake import verify
            try:
                verify(g)
                check="matched"
            except ValueError as exc:
                check=str(exc)
        groups.append(dict(name=g.name,rig=g.rig.name if g.rig else None,bones=bones,
                           missing=[n for n in bones if not g.rig or n not in g.rig.pose.bones],
                           original=g.original.name if g.original else None,original_slot=g.slot_id,
                           active=ad.action.name if ad and ad.action else None,
                           active_slot=ad.action_slot.identifier if ad and ad.action_slot else None,
                           baked_slot=g.baked_slot,bake_check=check,
                           enabled=g.enabled,preset=g.preset,baked=g.baked.name if g.baked else None))
    report=dict(blender=bpy.app.version_string,plugin=m.bl_info["version"],target=m.bl_info["blender"],
                panel=bpy.types.DB_PT_main.bl_category,scene=scene.name,
                frames=[scene.frame_start,scene.frame_end],live=db.live,groups=groups)
    print("DYNAMIC_BONES "+json.dumps(report,ensure_ascii=True))

if __name__=="__main__":
    inspect()
