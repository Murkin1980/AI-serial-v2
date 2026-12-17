"""Observe existing files only. Never changes values, saves or renders."""
import bpy, json,sys,pathlib
root=pathlib.Path(sys.argv[-1]).resolve()
result={}
for file in sorted(root.rglob('*.blend')):
    bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
    r=result[file.relative_to(root).as_posix()]={'reader':bpy.app.version_string,'written':list(bpy.data.version),'frames':{},'curves':{}}
    arm=bpy.data.objects.get('Human.rigify')
    obj=next((o for o in bpy.data.objects if o.type=='MESH' and o.data.shape_keys and '!ex-jawOpen' in o.data.shape_keys.key_blocks),None)
    if not (arm and obj):continue
    keys=obj.data.shape_keys
    r['mesh']=obj.name
    r['modifiers']=[(m.type,m.show_viewport,m.show_render) for m in obj.modifiers]
    r['shape_count']=len(keys.key_blocks)
    for block in (arm,keys):
        a=block.animation_data
        if a and a.action:
            for fc in a.action.fcurves:
                if any(q in fc.data_path for q in ['jaw_master','jawOpen','Smile']):
                    r['curves'][fc.data_path+':'+str(fc.array_index)]=[list(p.co) for p in fc.keyframe_points]
    for frame in ([1,10,48,80,176,200,224,240] if 'DEMO' in file.name else [1,10]):
        bpy.context.scene.frame_set(frame)
        j=arm.pose.bones['jaw_master']
        r['frames'][frame]={'xyz':list(j.rotation_euler),'mode':j.rotation_mode,'basis':list(j.matrix_basis.to_quaternion()),'values':{n:keys.key_blocks['!ex-'+n].value if '!ex-'+n in keys.key_blocks else None for n in ['jawOpen','mouthSmileLeft','mouthSmileRight']}}
print('OBSERVATIONS '+json.dumps(result,sort_keys=True))
