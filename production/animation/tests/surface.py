"""No edits. Candidate triangle crossings in evaluated V1, not a semantic lip segmentation."""
import bpy,sys,json
from mathutils.bvhtree import BVHTree
obj=bpy.data.objects['CP_CHAR_01_complete_character']
res={'modifiers':[dict(name=m.name,target=m.object.name if getattr(m,'object',None) else None,mask=m.vertex_group,multi=getattr(m,'use_multi_modifier',None),groups=getattr(m,'use_vertex_groups',None),render=m.show_render,viewport=m.show_viewport) for m in obj.modifiers],'frames':{}}
def pierce(a,b,c,d,e):
    # strict intersection segment ab with interior of cde
    u=d-c;v=e-c;n=u.cross(v)
    if n.length<1e-12:return False
    n.normalize();s=n.dot(a-c);t=n.dot(b-c)
    if s*t>=0 or min(abs(s),abs(t))<=1e-6:return False
    p=a+(b-a)*(s/(s-t))
    return all((y-x).cross(p-x).dot(n)>1e-6*(y-x).length for x,y in [(c,d),(d,e),(e,c)])
from mathutils import Vector as V
base=[V(p) for p in [(0,0,0),(1,0,0),(0,1,0)]]
assert pierce(V((.2,.2,-1)),V((.2,.2,1)),*base)
assert not pierce(V((.2,.2,0)),V((.2,.2,1)),*base)
assert not pierce(V((.2,.2,.1)),V((.2,.2,1)),*base)
for frame in (1,10,48,80,200,224,240):
    bpy.context.scene.frame_set(frame)
    ob=obj.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ob.to_mesh()
    m.calc_loop_triangles();vs=[v.co.copy() for v in m.vertices];fs=[tuple(t.vertices) for t in m.loop_triangles]
    tr=BVHTree.FromPolygons(vs,fs,all_triangles=True)
    pairs=set()
    for i,j in tr.overlap(tr):
        if i==j or set(fs[i])&set(fs[j]):continue
        pairs.add(tuple(sorted((i,j))))
    hit=[]
    for i,j in sorted(pairs):
        if any(pierce(vs[a[k]],vs[a[(k+1)%3]],*(vs[q] for q in b)) for a,b in [(fs[i],fs[j]),(fs[j],fs[i])] for k in range(3)):
            hit.append([i,j])
    groups={};cross=[];lips=[]
    for i,j in hit:
        labels=[]
        for t in [i,j]:
            weights={}
            for v in fs[t]:
                for g in m.vertices[v].groups:
                    name=obj.vertex_groups[g.group].name
                    if name.startswith('DEF-'):weights[name]=weights.get(name,0)+g.weight
            label=max(weights,key=weights.get) if weights else 'unmapped'
            labels.append(label)
            groups[label]=groups.get(label,0)+1
        if any(x.startswith('DEF-lip.') for x in labels): lips.append([i,j])
        if all(any(x.startswith('DEF-lip.'+side+'.') for x in labels) for side in ['T','B']):
            cross.append(dict(ids=[i,j],labels=labels,vertices=[[list(vs[k]) for k in fs[t]] for t in [i,j]]))
    res['frames'][frame]=dict(lip_pairs=len(lips),upper_lower=len(cross),witness=cross[:1],vertices=len(vs),triangles=len(fs),candidates=len(pairs),strict=len(hit),examples=hit[:5],dominant_group_counts=groups)
    ob.to_mesh_clear()
print('SURFACE '+json.dumps(res))
