"""Cardstock model construction helpers. Coordinates are in decimeters, +Y forward."""
import bpy, bmesh, os, sys, math, random
from pathlib import Path
from math import pi, sin, cos, radians, atan2, sqrt
from mathutils import Vector as V, Matrix, Euler
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'godot/models'
OUT.mkdir(exist_ok=True,parents=True)
random.seed(73)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
scene.unit_settings.scale_length=1 # game scale, 1 game unit per 10 cm
scene.render.engine='CYCLES'
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.cycles.use_denoising=True
scene.cycles.max_bounces=5
scene.cycles.diffuse_bounces=3
scene.cycles.glossy_bounces=2
scene.cycles.use_adaptive_sampling=True
scene.cycles.adaptive_threshold=.05
try:
    prefs=bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type='OPTIX'
    prefs.get_devices()
    for d in prefs.devices: d.use=(d.type=='OPTIX')
    if any(d.use for d in prefs.devices): scene.cycles.device='GPU'
except Exception as e: print('Using CPU',e)
scene.world=bpy.data.worlds.new('Daylight')
scene.world.use_nodes=True
scene.world.node_tree.nodes.get('Background').inputs[0].default_value=(.72,.84,1.0,1)
scene.world.node_tree.nodes.get('Background').inputs[1].default_value=.45
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=.45
bpy.context.preferences.filepaths.save_version=0
def rgb(h):
    def lin(a): return a/12.92 if a<=.04045 else ((a+.055)/1.055)**2.4
    return tuple(lin(int(h[i:i+2],16)/255) for i in [0,2,4])+(1,)
mats={}
def mat(key,h,metal=0,glow=0,grain=True):
    m=bpy.data.materials.new(key)
    m.diffuse_color=rgb(h);m.use_nodes=True
    nt=m.node_tree; p=nt.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=rgb(h)
    p.inputs['Roughness'].default_value=.77 if metal==0 else .38
    p.inputs['Metallic'].default_value=metal
    if glow:
        p.inputs['Emission Color'].default_value=rgb(h)
        p.inputs['Emission Strength'].default_value=glow
    if grain and not glow and not metal:
        def node(k,x,y):
            n=nt.nodes.new('ShaderNode'+k);n.location=(x,y);return n
        tex=node('TexCoord',-1200,0)
        noise=node('TexNoise',-950,0)
        noise.inputs['Scale'].default_value=93
        noise.inputs['Detail'].default_value=3.7
        noise.inputs['Roughness'].default_value=.76
        nt.links.new(tex.outputs['Object'],noise.inputs['Vector'])
        bump=node('Bump',-310,-230)
        bump.inputs['Strength'].default_value=.32
        bump.inputs['Distance'].default_value=.007
        nt.links.new(noise.outputs[0],bump.inputs['Height'])
        nt.links.new(bump.outputs[0],p.inputs['Normal'])
        mix=node('MixRGB',-320,150)
        mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1
        mix.inputs[1].default_value=rgb(h)
        scale=node('MapRange',-630,170)
        for s,val in zip([1,2,3,4],[.21,.78,.61,1.3]):scale.inputs[s].default_value=val
        nt.links.new(noise.outputs[0],scale.inputs[0])
        nt.links.new(scale.outputs[0],mix.inputs[2])
        nt.links.new(mix.outputs[0],p.inputs['Base Color'])
    mats[key]=m
for k,h in dict(orange='FF8215',tangerine='EA5406',honey='FFB52B',amber='AE390D',ivory='FFE8BB',milk='FFF5DC',fold='D5A675',charcoal='302933',black='161422',steel='665A56',brick='C62921',red='FC3F25',plum='500D31',bordeaux='800E3C',berry='BB0748',rose='ED0C57',pink='FF307A',blush='FF6196',lemon='FFCB42',card='C18B57',endgrain='DEA96A',oak='D39860',kraft='F0BF80',walnut='845133',coffee='583632',sand='E4C092',paper='FFF1D5',mint='84ACA0',sage='577F74',marine='1B4752',teal='078989',aqua='22B8AA',blue='5F99B3',navy='244054',ice='B7DCD4',lilac='B3A6CE',ochre='DA9232',coral='E46244',leaf='779736',lime='B0C952',pine='365B31',olive='587C38',stem='608143',soil='553728',wall='87B2AA',floor='AA724F',cloud='FFFBED').items():mat(k,h)
mat('gold','ECB152',.56);mat('nickel','D2AE81',.52)
mat('lit','2AF9FF',glow=3);mat('lcd','047594',glow=.34)
mat('eye','FFF1B1',glow=.55);mat('pinkled','FF1769',glow=.48)
mat('bulb','FFE9AB',glow=3);mat('sky','8ECEFF',glow=.75)
def collection(n,linked=False):
    c=bpy.data.collections.new(n)
    if linked:scene.collection.children.link(c)
    c.use_fake_user=True
    return c
def start(n):
    global col,parent
    col=collection(n)
    parent=None
    return col
def put(o,xyz=(0,0,0),rot=(0,0,0)):
    col.objects.link(o)
    if parent:
        o.parent=parent
        o.location=V(xyz)-V(parent['pivot'])
    else:o.location=xyz
    if hasattr(rot,'to_euler'):rot=rot.to_euler()
    o.rotation_euler=rot
    return o
def pivot(n,xyz=(0,0,0),base=None):
    global parent
    parent=base
    p=put(bpy.data.objects.new(n,None),xyz)
    p.empty_display_size=.095;p['pivot']=list(xyz)
    parent=p
    return p
def use(p):
    global parent
    parent=p
def mesh(n,v,f,m,xyz=(0,0,0),bev=0,rot=(0,0,0),indices=None):
    d=bpy.data.meshes.new(n)
    d.from_pydata(v,[],f)
    for a in ([m] if isinstance(m,str) else m):d.materials.append(mats[a])
    if indices is not None:
        for poly,j in zip(d.polygons,indices):poly.material_index=j
    bm=bmesh.new();bm.from_mesh(d)
    if len(f)>1:bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    bm.to_mesh(d);bm.free();d.update()
    o=put(bpy.data.objects.new(n,d),xyz,rot)
    if bev:
        b=o.modifiers.new('Fold radius','BEVEL');b.width=bev;b.segments=1 if bev<.025 else 2;b.limit_method='ANGLE';b.angle_limit=.42
        b.harden_normals=True
        w=o.modifiers.new('Panel normals','WEIGHTED_NORMAL');w.keep_sharp=True
    return o
def loft(n,rows,m,bev=0,xyz=(0,0,0),rot=(0,0,0),cap=True):
    count=len(rows[0]);v=sum(rows,[]);f=[]
    if cap:f=[tuple(range(count)),tuple(range(len(v)-count,len(v)))]
    for j in range(len(rows)-1):
        for i in range(count):
            k=j*count+i;t=j*count+(i+1)%count
            f.append((k,t,t+count,k+count))
    return mesh(n,v,f,m,xyz,bev,rot)
def cub(n,p,d,m,bev=.01,rot=(0,0,0)):
    a,b,c=[x/2 for x in d]
    return loft(n,[[(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)] for z in (-c,c)],m,bev,p,rot)
def cham(n,p,d,m,cut=.04,bev=.006,rot=(0,0,0),taper=1):
    a,b,c=[x/2 for x in d];q=min(a*.93,c*.93,cut)
    shape=[(-a+q,-c),(a-q,-c),(a,-c+q),(a,c-q),(a-q,c),(-a+q,c),(-a,c-q),(-a,-c+q)]
    return loft(n,[[(x*t,y,z*t) for x,z in shape] for y,t in [(-b,1),(b,taper)]],m,bev,p,rot)
def hull(n,layers,m,bev=.005):
    # layers: x, y, z, width, depth, corner cut
    rows=[]
    for x,y,z,w,d,q in layers:
        a=w*.5;b=d*.5;q=min(a*.95,b*.95,q)
        rows.append([(x+i,y+j,z) for i,j in [(-a+q,-b),(a-q,-b),(a,-b+q),(a,b-q),(a-q,b),(-a+q,b),(-a,b-q),(-a,-b+q)]])
    return loft(n,rows,m,bev)
def plate(n,pts,y,depth,m,bev=.003):
    return loft(n,[[(x,t,z) for x,z in pts] for t in (y-depth/2,y+depth/2)],m,bev)
def lathe(n,a,b,profile,m,N=12,bev=0,closed=False):
    direction=V(b)-V(a);lng=direction.length
    rows=[[(r*cos(2*pi*(j+.5)/N),r*sin(2*pi*(j+.5)/N),z*lng) for j in range(N)] for z,r in profile]
    if closed:rows.append(rows[0])
    return loft(n,rows,m,bev,a,direction.to_track_quat('Z','Y'),not closed)
def rod(n,a,b,r,m,N=12,bev=.002,r2=None):
    return lathe(n,a,b,[(0,r),(1,r if r2 is None else r2)],m,N,bev)
def cyl(n,p,r,l,m,axis='Z',N=12,bev=.002):
    h=V({'X':(l*.5,0,0),'Y':(0,l*.5,0),'Z':(0,0,l*.5)}[axis])
    return rod(n,V(p)-h,V(p)+h,r,m,N,bev)
def ring(n,p,r,inside,l,m,axis='Y',N=16):
    h=V({'X':(l*.5,0,0),'Y':(0,l*.5,0),'Z':(0,0,l*.5)}[axis])
    return lathe(n,V(p)-h,V(p)+h,[(0,inside),(0,r),(1,r),(1,inside)],m,N,0,True)
def wire(n,pts,r,m,N=8,steps=3):
    points=list(map(V,pts))
    def lerp(a,b,c,d,t):
        return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*(t*t*t))
    v=[]
    for j in range(len(points)-1):
        for i in range(steps):
            v.append(lerp(points[max(j-1,0)],points[j],points[j+1],points[min(len(points)-1,j+2)],i/steps))
    v.append(points[-1])
    rows=[];side=V((0,1,0))
    for j,p in enumerate(v):
        t=(v[min(j+1,len(v)-1)]-v[max(0,j-1)]).normalized()
        if abs(t.dot(side))>.99:side=t.orthogonal()
        up=t.cross(side).normalized();side=up.cross(t).normalized()
        rows.append([p+r*(side*cos(i*2*pi/N)+up*sin(i*2*pi/N)) for i in range(N)])
    return loft(n,rows,m)
def inst(lib,n,loc,angle=0,s=1,tilt=0,roll=0):
    o=put(bpy.data.objects.new(n,None),loc,(tilt,roll,angle));o.empty_display_size=.1
    o.instance_type='COLLECTION';o.instance_collection=lib;o.scale=(s,s,s)
    return o
def switch(c):
    global col,parent
    col=c;parent=None
def folded(n,a,b,c,d,tip,ms):
    return mesh(n,[a,b,c,d,tip],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(0,3,2,1)],ms,indices=[0,1,0,1,0])
def stud(p,r=.047,axis='Y',m='gold'):
    cyl('Brass fastener',p,r,.018,m,axis,8,.003)
    cyl('Countersink',p,r*.47,.021,'amber',axis,6,0)
