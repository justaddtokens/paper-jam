from pathlib import Path
def load(name):
    path=Path(__file__).with_name(name+'.py')
    exec(compile(path.read_text(encoding='utf-8'),str(path),'exec'),globals())
load('paper')
load('fighter')
load('virus')
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def look(o,target):
    o.rotation_euler=(V(target)-o.location).to_track_quat('-Z','Y').to_euler()
    return o
def camera(name,at,to,lens,focus=0,f=3.5):
    d=bpy.data.cameras.new(name);o=put(bpy.data.objects.new(name,d),at)
    look(o,to);d.lens=lens;d.clip_start=.02;d.clip_end=200;scene.camera=o
    if focus:
        d.dof.use_dof=True;d.dof.focus_distance=focus;d.dof.aperture_fstop=f
    return o
def light(n,at,to,power,size,color='FFF1D3',kind='AREA'):
    d=bpy.data.lights.new(n,kind);d.energy=power;d.color=rgb(color)[:3]
    if kind=='AREA':d.shape='DISK';d.size=size
    elif kind=='SUN':d.angle=size
    else:d.shadow_soft_size=size
    return look(put(bpy.data.objects.new(n,d),at),to)
def render(n,x=1920,y=1080,samples=36):
    if 'draft' in args:x=x//2;y=y//2;samples=6
    scene.render.resolution_x=x;scene.render.resolution_y=y
    scene.cycles.samples=samples
    scene.render.filepath=str(ROOT/('build' if 'draft' in args else 'renders')/(n+'.png'))
    bpy.ops.render.render(write_still=True)
def save(n):
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active;space.region_3d.view_perspective='CAMERA'
            space.overlay.show_overlays=False;space.shading.color_type='MATERIAL';space.clip_start=.01
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/(n+'.blend')),compress=True)
fighter=build_fighter();missile=missile_body()
bugs=[build_virus(p) for p in ['Crawler','Jumper','Climber']]
if 'siege' in args:
    load('siege')
    if 'export' in args:load('export')
elif 'studio' in args:
    switch(collection('Worktable',True))
    cub('Cutting mat',(0,0,-.08),(140,140,.16),'mint',.002)
    inst(fighter,'Sentry',(1.32,0,0),.078,1.25)
    inst(bugs[0],'Runner',(-.844,.64,.013),-.43,1.04,.12)
    inst(bugs[1],'Leap',(-1.246,-.37,1.23),-.41,1.01,.15,-.07)
    inst(bugs[2],'Cable star',(-2.856,.316,.612),-.47,.96,.18,.063)
    wire('USB lead',[(-3.28,.26,-1),(-3.07,.192,.61),(-3.05,.153,1.3),(-3.125,.143,2.39),(-3.42,.18,4)],.084,'teal',12,12)
    camera('Lineup',(5.11,12.14,4.83),(-.032,.032,1.233),61)
    scene.view_settings.exposure=-.14
    scene.view_settings.look='AgX - High Contrast'
    light('Softbox',(4,2,6),(0,0,1),630,2.6)
    light('Rim',(-2,-3,4),(0,0,1),685,3,'FFF0CA')
    light('Bounce',(-3,4,3),(0,0,1),134,4,'EAF9FF')
    render('Characters',2160,1216,48)
else:
    load('office')
    if 'export' in args:load('export')
