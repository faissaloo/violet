"""Run from the Violet theme root with the same bpy interpreter as render.py."""
from pathlib import Path
import json, struct, sys
import numpy as np

output = Path("build/live/Violet/scalable/apps")
output.mkdir(parents=True, exist_ok=True)
requested = set(sys.argv[1:])

def export(name):
    if name not in sys.argv[1:]:
        return
    # Keep the actual shells, fasteners and separate moving-depth surfaces.
    # Fine lettering and grain are already baked into the Cycles projection.
    scene = s
    # Flatten the floral relief under the transparent CD lid into its baked cover.
    if name == "elisa":
        for o in root.children_recursive:
            if o.modifiers.get("cuticle"): o.hide_render = True
    deps = b.context.evaluated_depsgraph_get()
    vertices, groups, paper_uv = [], {}, []
    count = 0
    for obj in root.children_recursive:
        if obj.type not in ('MESH','CURVE','SURFACE') or obj.hide_render:
            continue
        ob = obj.evaluated_get(deps)
        mesh = ob.to_mesh()
        try:
            if not mesh.polygons:
                continue
            mesh.calc_loop_triangles()
            xyz = np.empty((len(mesh.vertices),3), dtype='<f4')
            mesh.vertices.foreach_get("co",xyz.ravel())
            # Moving sheets uncover each other. Sample clean linen from the
            # front sheet instead of projecting every tab onto every sheet.
            if obj.get("live_paper"):
                # Follow the exposed strip between the tabs and the stitched cover.
                u = (xyz[:,0]/3.741+.5)*296+92
                v = 99+(u-92)*.051+(.5-xyz[:,1]/3.171)*21+(.5-xyz[:,2]/.074)*4
                paper_uv.append((count,np.column_stack([u,v])/512))
            mat = np.array(ob.matrix_world, dtype='<f4')
            xyz = (xyz @ mat[:3,:3].T + mat[:3,3])/scene.camera.data.ortho_scale
            if np.ptp(xyz,axis=0).max()<.012:
                continue
            tri = np.empty((len(mesh.loop_triangles),3),dtype='<i4')
            mesh.loop_triangles.foreach_get("vertices",tri.ravel())
            vertices.append(xyz)
            groups.setdefault(obj.get("live_tab",-1), []).append(tri+count)
            count+=len(xyz)
        finally:
            ob.to_mesh_clear()
    xyz=np.vstack(vertices)
    uv=xyz[:,:2]*[1,-1]+.5
    for start,coords in paper_uv:
        uv[start:start+len(coords)] = coords
    sections = [np.vstack(groups[k]).astype('<u4') for k in sorted(groups)]
    tri=np.vstack(sections)
    png=Path(outdir,name+'.png').read_bytes()
    if name=='network' and outdir=='preview/controls': name='globe'
    data=bytearray()
    views=[]
    for chunk in [xyz.astype('<f4').tobytes(),uv.astype('<f4').tobytes(),tri.tobytes(),png]:
        views.append(dict(buffer=0,byteOffset=len(data),byteLength=len(chunk)))
        data.extend(chunk)
        data.extend(bytes(-len(data)%4))
    doc=dict(asset=dict(version="2.0",generator="Violet Cycles projection"),
        scene=0,scenes=[dict(nodes=[0])],nodes=[dict(mesh=0,name=name)],
        meshes=[dict(primitives=[dict(attributes=dict(POSITION=0,TEXCOORD_0=1),indices=2,material=0)])],
        buffers=[dict(byteLength=len(data))],bufferViews=views,
        accessors=[dict(bufferView=0,componentType=5126,count=count,type='VEC3',
                        min=xyz.min(0).tolist(),max=xyz.max(0).tolist()),
                   dict(bufferView=1,componentType=5126,count=count,type='VEC2'),
                   dict(bufferView=2,componentType=5125,count=tri.size,type='SCALAR')],
        textures=[dict(source=0)],images=[dict(bufferView=3,mimeType="image/png")],
        materials=[dict(doubleSided=True,alphaMode="MASK",alphaCutoff=.1,
                        pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0))])
    if len(sections)>1:
        assert name=="dolphin" and sorted(groups)==list(range(-1,6))
        # All seven parts share the camera projection. Split only the index ranges.
        doc["accessors"][2]["count"]=sections[0].size
        offset=sections[0].nbytes
        doc["nodes"][0]["children"]=list(range(1,len(sections)))
        for i,part in enumerate(sections[1:],1):
            doc["nodes"].append(dict(mesh=i,name=f"Divider {i}"))
            doc["meshes"].append(dict(primitives=[dict(
                attributes=dict(POSITION=0,TEXCOORD_0=1),indices=len(doc["accessors"]),material=0)]))
            doc["accessors"].append(dict(bufferView=2,byteOffset=offset,
                componentType=5125,count=part.size,type="SCALAR"))
            offset+=part.nbytes
        def keys(values,kind):
            buf=np.asarray(values,dtype="<f4")
            desc=dict(bufferView=len(views),componentType=5126,count=len(buf),type=kind)
            if kind=="SCALAR":
                desc.update(min=[float(buf.min())],max=[float(buf.max())])
            views.append(dict(buffer=0,byteOffset=len(data),byteLength=buf.nbytes))
            data.extend(buf.tobytes())
            doc["accessors"].append(desc)
            return len(doc["accessors"])-1
        doc["animations"]=[]
        for event in ("hover","launch"):
            clip=dict(name="live.v1."+event,channels=[],samplers=[])
            for i in range(6):
                if event=="hover":
                    times=[0,.24]
                    lifts=[0,.033+.022*(i%2)]
                else:
                    t=.06+i*.095
                    times=[0,t,t+.14,t+.32,.98]
                    lifts=[0,0,.078,0,0]
                sampler=dict(input=keys(times,"SCALAR"),
                             output=keys([[0,h,0] for h in lifts],"VEC3"),interpolation="LINEAR")
                clip["samplers"].append(sampler)
                clip["channels"].append(dict(sampler=i,target=dict(node=i+1,path="translation")))
            doc["animations"].append(clip)
        doc["buffers"][0]["byteLength"]=len(data)
    header=json.dumps(doc,separators=(',',':')).encode()
    header+=b' '*(-len(header)%4)
    (output/(name+'.glb')).write_bytes(struct.pack('<4sIII4s',b'glTF',2,28+len(header)+len(data),len(header),b'JSON')+header+struct.pack('<I4s',len(data),b'BIN\0')+data)
    print(name,len(tri),flush=True)

# Execute the same assembly scripts, replacing only the render stage and
# reducing tessellation on curved surfaces for the interactive mesh.
studio=Path(__file__).with_name('studio.py').read_text().replace('vertices=96','vertices=32').replace('major_segments=96,minor_segments=16','major_segments=40,minor_segments=8')
studio=studio[:studio.index(' if len(sys.argv)==1 or name in sys.argv:')]+' export(name)\n'+studio[studio.index(' for o in list(root.children_recursive)'):]
import re
# Both series use the masters in build/masters. Only invoke each model's own builder.
from series import modules,model_names
series={name for module in ['atelier',*modules] for name in model_names(module)}
all_masters={p.stem for p in Path("build/masters").glob("*.png")}
for script,keys in [('miniatures.py',all_masters-series),('atelier.py',series&all_masters)]:
    if requested:keys &= requested
    if not keys:continue
    sys.argv=[script,'--icon-only',*sorted(keys)]
    code=Path(__file__).with_name(script).read_text()
    line=next(row for row in code.splitlines() if 'studio.py' in row)
    exec(code.replace(line,"exec(studio)"))
