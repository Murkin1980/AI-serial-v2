"""Local CP5.12 control-frame adapter; Blender Director core remains read-only."""
from __future__ import annotations

import argparse, hashlib, json, math, sys, time
from pathlib import Path
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

DIRECTOR_SCRIPTS = Path(r"C:\Projects\murat-project-engineer-blender-director-motion-library\skills\blender-director\scripts")
sys.path.insert(0, str(DIRECTOR_SCRIPTS))
from build_rig_demo import (add_cube, add_sphere, aim_at, apply_motion, attach_bone_visuals,
    clear_scene, create_armature, file_record, material, pose_export, setup_compositor,
    write_json)
from camera_library import check_clearance, sample_path
from motion_library import BONES, pose_for_motion

FPS, WIDTH, HEIGHT = 16, 832, 480
CONTROL = (64, 240, 416)

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''): h.update(b)
    return h.hexdigest()

def bedroom_scene():
    clear_scene(); scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE_NEXT'; scene.render.resolution_x=WIDTH; scene.render.resolution_y=HEIGHT
    scene.render.resolution_percentage=100; scene.render.fps=FPS; scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.color_mode='RGB'; scene.render.image_settings.color_depth='8'; scene.render.film_transparent=False
    scene.world.color=(0.018,0.028,0.045)
    wall=material('provisional_wall',(0.16,0.18,0.20)); floor=material('provisional_floor',(0.08,0.09,0.10))
    bedmat=material('bed_frame',(0.20,0.12,0.10)); sheet=material('rumpled_sheet',(0.38,0.40,0.42)); wood=material('bedside_wood',(0.20,0.13,0.09)); phone=material('phone_proxy',(0.03,0.04,0.05));
    add_cube('floor',(0,0,-0.1),(6,6,0.1),floor); add_cube('wall_back',(0,4.5,2.5),(6,0.1,2.5),wall); add_cube('wall_left',(-5.5,0,2.5),(0.1,4.5,2.5),wall)
    add_cube('bed_frame',(0,0.55,0.48),(2.1,2.0,0.28),bedmat); add_cube('mattress',(0,0.55,0.88),(2.0,1.85,0.20),sheet)
    add_cube('pillow',(-0.65,1.75,1.15),(1.15,0.38,0.14),sheet); add_cube('blanket',(0,-0.25,1.10),(1.92,1.05,0.12),sheet)
    add_cube('bedside_table',(2.65,1.55,0.75),(0.45,0.45,0.75),wood); add_cube('phone',(2.65,1.55,1.55),(0.16,0.28,0.035),phone); add_cube('clock',(2.65,1.30,1.48),(0.18,0.05,0.16),phone)
    add_cube('window',( -3.8,4.34,2.8),(1.2,0.04,1.3),material('window_morning',(0.20,0.30,0.42)))
    arm, defs=create_armature(); arm.scale=(0.82,0.82,0.82); attach_bone_visuals(arm,defs,material('neutral_proxy',(0.18,0.42,0.62)))
    # Keep the reusable armature authoritative for pose export, but use a stable
    # neutral proxy skin for the control image. The core fixture's bone visuals
    # are intentionally hidden because their fixture parenting is not a final skin.
    for obj in bpy.data.objects:
        if obj.name.startswith('visual_'): obj.hide_render=True
    proxy_mat=material('neutral_proxy_skin',(0.18,0.42,0.62)); proxy_head=add_sphere('proxy_head',(-0.4,1.55,1.25),(0.30,0.30,0.34),proxy_mat)
    proxy_body=add_cube('proxy_body',(-0.4,0.35,1.18),(0.42,1.15,0.22),proxy_mat)
    proxy_arm=add_cube('proxy_right_arm',(0.55,0.95,1.2),(0.12,0.62,0.12),proxy_mat)
    proxy_torso=add_cube('proxy_sitting_torso',(-0.4,0.42,1.75),(0.42,0.32,0.85),proxy_mat); proxy_torso.hide_render=True
    proxy_sitting_head=add_sphere('proxy_sitting_head',(-0.4,0.42,2.75),(0.30,0.30,0.34),proxy_mat); proxy_sitting_head.hide_render=True
    proxy_sitting_arm=add_cube('proxy_sitting_arm',(0.25,0.30,1.75),(0.12,0.55,0.12),proxy_mat); proxy_sitting_arm.hide_render=True
    cam_data=bpy.data.cameras.new('E01-S006_control_camera'); cam=bpy.data.objects.new('E01-S006_control_camera',cam_data); bpy.context.collection.objects.link(cam); scene.camera=cam
    bpy.ops.object.light_add(type='AREA', location=(-3.2,2.0,5.8)); key=bpy.context.object; key.name='soft_morning_window_light'; key.data.energy=480; key.data.size=4.0; aim_at(key,(0,0.5,1.0))
    bpy.ops.object.light_add(type='AREA', location=(3.5,-1.0,3.0)); fill=bpy.context.object; fill.data.energy=120; fill.data.size=3.0; aim_at(fill,(0,0.5,1.1))
    return scene, arm, cam, defs, (proxy_head,proxy_body,proxy_arm,proxy_torso,proxy_sitting_head,proxy_sitting_arm)

def state_for_frame(frame: int):
    if frame <= 128: return 'idle', 'close_up', (0.0, 1.15, 1.35), math.radians(72)
    if frame <= 352: return 'sit_down', 'medium_shot', (-0.2, 0.5, 1.75), math.radians(8)
    return 'look_at', 'dolly_in', (-0.35, 0.42, 2.25), 0.0

def run(job_path: Path, root: Path):
    job=json.loads(job_path.read_text(encoding='utf-8')); root.mkdir(parents=True,exist_ok=True)
    for d in ('frames/rgb','frames/depth','frames/normal','poses','camera_projection','logs'): (root/d).mkdir(parents=True,exist_ok=True)
    scene, arm, cam, defs, proxy=bedroom_scene(); depth_node, normal_node=setup_compositor(scene,root)
    clearance={n:check_clearance(n) for n in ('close_up','medium_shot','dolly_in')}
    manifest={'schema_version':'1.0','job_id':job['job_id'],'state':'PREPARED','profile':'PREVIEW_CONTROL','environment_status':'PENDING_ENV04','camera_clearance':clearance,'frames':{},'full_render':'BLOCKED_UNTIL_ENV04_RECONCILIATION'}
    write_json(root/'armature.json',{'schema_version':'1.0','skeleton_id':'simple_humanoid_v1','bones':[{'name':n,'parent':defs[n][2],'head':defs[n][0],'tail':defs[n][1]} for n in BONES]})
    write_json(root/'control_maps.json',{'schema_version':'1.0','format':'neutral-pose-map-v1','fk':list(BONES),'ik':{'left_hand':'hand.L','right_hand':'hand.R','left_foot':'foot.L','right_foot':'foot.R'},'camera_projection':'normalized-xy-depth','wan_vace_compatibility':'NOT_CLAIMED'})
    for frame in CONTROL:
        motion,preset,target,tilt=state_for_frame(frame); scene.frame_set(frame); apply_motion(arm,motion,0.5); arm.rotation_euler=(tilt,0,0); arm.location=(0,0.2,0.05)
        lying = frame <= 128
        for obj in proxy[:3]: obj.hide_render=not lying
        for obj in proxy[3:]: obj.hide_render=lying
        if not lying:
            proxy[3].rotation_euler=(0,0,0); proxy[5].rotation_euler=(0,0,0)
        path=sample_path(preset,(frame-1)/479.0,target=target); cam.location=path['location']; cam.data.lens=path['focal_length']; aim_at(cam,tuple(path['target']))
        rgb=root/'frames/rgb'/f'frame_{frame:06d}.png'; depth=root/'frames/depth'/f'frame_{frame:06d}.exr'; normal=root/'frames/normal'/f'frame_{frame:06d}.exr'; depth_node.file_slots[0].path=f'frame_{frame:06d}'; normal_node.file_slots[0].path=f'frame_{frame:06d}'; scene.render.filepath=str(rgb)
        t=time.perf_counter(); bpy.ops.render.render(write_still=True); elapsed=time.perf_counter()-t
        for pass_name,expected in (('depth',depth),('normal',normal)):
            found=sorted((root/'frames'/pass_name).glob(f'frame_{frame:06d}*.exr'),key=lambda p:p.stat().st_mtime)
            if not found: raise RuntimeError(f'missing {pass_name} frame {frame}')
            if found[-1]!=expected: found[-1].replace(expected)
        pose,proj=pose_export(arm,cam,scene,root,frame,motion,0.5)
        manifest['frames'][str(frame)]={'state':'COMPLETE','segment_id':('SH01' if frame<=128 else 'SH02' if frame<=352 else 'SH03'),'motion':motion,'camera':preset,'render_seconds':round(elapsed,4),'outputs':{k:file_record(root,p) for k,p in {'rgb':rgb,'depth':depth,'normal':normal,'pose':pose,'projection':proj}.items()}}
        write_json(root/'rig_manifest.json',manifest)
    manifest['state']='PARTIAL_CONTROL'; bpy.ops.wm.save_as_mainfile(filepath=str(root/'E01-S006-provisional-control.blend')); manifest['scene_file']=file_record(root,root/'E01-S006-provisional-control.blend'); write_json(root/'rig_manifest.json',manifest)
    print(json.dumps({'state':manifest['state'],'frames':list(manifest['frames']),'root':str(root)},ensure_ascii=False))

if __name__=='__main__':
    raw=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]; ap=argparse.ArgumentParser(); ap.add_argument('--job',type=Path,required=True); ap.add_argument('--root',type=Path,required=True); a=ap.parse_args(raw); run(a.job,a.root)
