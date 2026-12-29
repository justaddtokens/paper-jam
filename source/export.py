"""Batch rigid paper panels by pivot and material. Export indexed, Y-up glTF 2.0."""
import struct, json, zlib
from collections import defaultdict
from array import array
def grain_tile():
    rng=random.Random(55)
    def chunk(kind,data):
        return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data))
    size=128
    dots=bytes(max(199,min(255,int(rng.gauss(244,10)))) for i in range(size*size))
    rows=b''.join(b'\x00'+dots[i:i+size] for i in range(0,len(dots),size))
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',size,size,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(rows))+chunk(b'IEND',b'')
def xyz(p):return (p.x,p.z,-p.y)
def export_model(c):
    scene.collection.children.link(c)
    bpy.context.view_layer.update()
    deps=bpy.context.evaluated_depsgraph_get()
    nodes=[o for o in c.objects if o.type=='EMPTY']
    nodeids={p:i for i,p in enumerate(nodes)}
    data=dict(asset=dict(version='2.0',generator='Paper Jam'),scene=0,scenes=[dict(nodes=[i for i,p in enumerate(nodes) if not p.parent])],nodes=[],materials=[],meshes=[],bufferViews=[],accessors=[])
    raw=bytearray()
    def view(block,target=0):
        raw.extend(b'\0'*(-len(raw)%4))
        item=dict(buffer=0,byteOffset=len(raw),byteLength=len(block))
        if target:item['target']=target
        data['bufferViews'].append(item);raw.extend(block)
        return len(data['bufferViews'])-1
    def acc(buf,kind,dimension,positions=False):
        idx=kind=='SCALAR'
        a=dict(bufferView=view(buf.tobytes(),34963 if idx else 34962),componentType=5125 if idx else 5126,count=len(buf)//dimension,type=kind)
        if positions:
            a.update(min=[min(buf[j::3]) for j in range(3)],max=[max(buf[j::3]) for j in range(3)])
        data['accessors'].append(a);return len(data['accessors'])-1
    data.update(images=[dict(bufferView=view(grain_tile()),mimeType='image/png')],textures=[dict(source=0)])
    mats_used={}
    def material(m):
        if m in mats_used:return mats_used[m]
        p=m.node_tree.nodes.get('Principled BSDF')
        metal=p.inputs['Metallic'].default_value
        glow=p.inputs['Emission Strength'].default_value
        color=list(m.diffuse_color)
        pbr=dict(baseColorFactor=color,roughnessFactor=p.inputs['Roughness'].default_value,metallicFactor=metal)
        matdata=dict(name=m.name,doubleSided=True,pbrMetallicRoughness=pbr)
        if glow:matdata['emissiveFactor']=[min(1,x*glow) for x in color[:3]]
        elif not metal and m.name not in ('Starburst','Cut edge'):pbr['baseColorTexture']={'index':0}
        mats_used[m]=len(data['materials']);data['materials'].append(matdata)
        return mats_used[m]
    triangles=0
    for pivot_node in nodes:
        item=dict(name=pivot_node.name,translation=xyz(pivot_node.location))
        if any(pivot_node.rotation_euler):
            q=pivot_node.rotation_euler.to_quaternion()
            item['rotation']=[q.x,q.z,-q.y,q.w]
        kids=[nodeids[p] for p in nodes if p.parent==pivot_node]
        if kids:item['children']=kids
        data['nodes'].append(item)
        batches=defaultdict(lambda: (array('f'),array('f'),array('f'),array('I'),{}))
        for o in c.objects:
            if o.type!='MESH' or o.parent!=pivot_node: continue
            ev=o.evaluated_get(deps)
            me=ev.to_mesh();me.calc_loop_triangles()
            mat=o.matrix_local;rot=mat.to_3x3()
            verts=[xyz(mat@v.co) for v in me.vertices]
            norms=[tuple(round(f,5) for f in xyz((rot@a.vector).normalized())) for a in me.corner_normals]
            for tri in me.loop_triangles:
                triangles+=1
                pos,nor,uv,ids,cache=batches[material(me.materials[tri.material_index])]
                for vi,li in zip(tri.vertices,tri.loops):
                    v=verts[vi];n=norms[li];key=(v,n)
                    if key not in cache:
                        cache[key]=len(cache)
                        pos.extend(v);nor.extend(n)
                        x,y,z=v
                        # Project the fibers onto the dominant plane of each fold.
                        axis=max(range(3),key=lambda a:abs(n[a]))
                        uv.extend((z if axis==0 else x,z if axis==1 else y))
                    ids.append(cache[key])
            ev.to_mesh_clear()
        if batches:
            primitives=[]
            for m,(pos,nor,uv,ids,_) in batches.items():
                attrs=dict(POSITION=acc(pos,'VEC3',3,True),NORMAL=acc(nor,'VEC3',3),TEXCOORD_0=acc(uv,'VEC2',2))
                primitives.append(dict(attributes=attrs,indices=acc(ids,'SCALAR',1),material=m))
            # Keep transforms as pure nodes so that importers preserve the sockets.
            item['mesh']=len(data['meshes'])
            data['meshes'].append(dict(name=pivot_node.name+'Panels',primitives=primitives))
    raw.extend(b'\0'*(-len(raw)%4))
    data['buffers']=[dict(byteLength=len(raw))]
    header=json.dumps(data,separators=(',',':')).encode()
    header+=b' '*(-len(header)%4)
    with (OUT/(c.name+'.glb')).open('wb') as dest:
        dest.write(struct.pack('<4sIIII',b'glTF',2,28+len(header)+len(raw),len(header),0x4E4F534A))
        dest.write(header);dest.write(struct.pack('<II',len(raw),0x004E4942));dest.write(raw)
    print('Export:',c.name,triangles,'triangles',len(nodes),'nodes',len(raw),'bytes')
    scene.collection.children.unlink(c)
for asset in (bugs if 'enemies' in args else [room,*bugs] if 'siege' in args else [fighter,missile,*bugs,room]):
    export_model(asset)
