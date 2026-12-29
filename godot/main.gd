extends Node3D

const Office=preload("res://office_world.gd")
const BUGS=[preload("res://models/Crawler.glb"),preload("res://models/Jumper.glb"),preload("res://models/Climber.glb")]
const MISSILE=preload("res://models/Missile.glb")
const HUD=preload("res://hud.gd")
const HOME=Vector3(-1.71,.004,1.15)
const WAVES=[42,65,88]
const SHOT_TIME=1./24.
const AIM_START=Vector2(720,382)
const LANES=[0,-3,2,-1,3,1,-2]
@onready var mech=$Fighter
var camera=Camera3D.new()
var hud=HUD.new()
var actors=Node3D.new()
var torso
var muzzle
var gun
var launch
var socket
var rotor
var flash=OmniLight3D.new()
var feet=[]
var sounds={}
var enemies=[]
var missiles=[]
var effects=[]
var mode="preview"
var wave=1
var score=0
var hp=8
var pending=0
var spawn_timer=0.
var elapsed=0.
var fire_cd=0.
var rockets=3
var cooldown=0.
var reload=0.
var spin=0.
var gait=0.
var hit=0.
var hurt=0.
var tutorial=0.
var firing=false
var cursor=AIM_START
var shot_count=0
var testing=false
var capturing=false
var test_failed=false
var last_wave=0.
var cube=BoxMesh.new()
var materials={}

func _ready():
    var args=OS.get_cmdline_user_args()
    testing="--smoke-test" in args or "--world-test" in args
    capturing="--capture" in args
    seed(117)
    add_child(actors)
    add_child(camera)
    camera.current=true
    camera.near=.04
    camera.far=104
    camera.fov=58.
    $Office/OfficeInterior.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    torso=mech.find_child("Torso",true,false)
    gun=mech.find_child("Shoulder_R",true,false)
    muzzle=mech.find_child("Muzzle",true,false)
    socket=mech.find_child("LaunchPoint",true,false)
    rotor=mech.find_child("Rotor",true,false)
    launch=mech.find_child("Launcher",true,false)
    for side in ["L","R"]:
        feet.append([mech.find_child("Hip_"+side,true,false),mech.find_child("Knee_"+side,true,false),mech.find_child("Ankle_"+side,true,false)])
    muzzle.add_child(flash)
    flash.light_color=Color("ffab37")
    flash.light_energy=0
    flash.omni_range=2.7
    setup_light()
    var layer=CanvasLayer.new()
    add_child(layer)
    hud.game=self
    layer.add_child(hud)
    if not testing:make_sounds()
    preview()
    if testing:call_deferred("run_test")
    elif capturing:call_deferred("take_pictures")

func setup_light():
    var world=WorldEnvironment.new()
    var env=Environment.new()
    env.background_mode=Environment.BG_COLOR
    env.background_color=Color("96d7f8")
    env.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color=Color("fff1db")
    env.ambient_light_energy=.37
    env.tonemap_mode=Environment.TONE_MAPPER_AGX
    env.tonemap_exposure=.96
    env.adjustment_enabled=true
    env.adjustment_saturation=1.14
    var forward_plus=RenderingServer.get_current_rendering_method()=="forward_plus"
    env.ssao_enabled=forward_plus
    env.ssao_radius=.52
    env.ssao_intensity=2.8
    env.ssao_power=1.55
    env.ssao_detail=.8
    world.environment=env
    add_child(world)
    var sun=DirectionalLight3D.new()
    add_child(sun)
    sun.look_at(Vector3(.75,-.73,.31))
    sun.light_energy=1.05
    sun.light_color=Color("ffe2af")
    sun.shadow_enabled=true
    sun.shadow_bias=.036
    sun.directional_shadow_max_distance=82
    if forward_plus:sun.light_angular_distance=1.31
    for a in [[Vector3(-3.8,4.9,-9.9),Color("ffedcc"),6.5,19.,true],
              [Vector3(3.9,4.7,2.3),Color("fff2db"),2.1,14.,false],
              [Vector3(-6,2.4,1.9),Color("61efff"),1.1,4.,false],
              [Vector3(-9,8,-24),Color("ffeac1"),13.,34.,false],
              [Vector3(10,10,-39),Color("ffefe2"),12.,31.,false],
              [Vector3(-.3,3.6,-49),Color("ffd68c"),15.,21.,true]]:
        var lamp=OmniLight3D.new()
        add_child(lamp)
        lamp.position=a[0]
        lamp.light_color=a[1]
        lamp.light_energy=a[2]
        lamp.omni_range=a[3]
        lamp.omni_attenuation=.65
        lamp.shadow_enabled=a[4]
        if forward_plus:lamp.light_size=.13

func make_sounds():
    var rng=RandomNumberGenerator.new()
    rng.seed=81
    for cfg in [["fire",.085,116.,.74],["rocket",.41,186.,.82],["pop",.136,675.,.21],["alarm",.315,214.,.09]]:
        var audio=AudioStreamWAV.new()
        audio.format=AudioStreamWAV.FORMAT_16_BITS
        audio.mix_rate=22050
        var n=int(cfg[1]*22050)
        var bytes=PackedByteArray()
        bytes.resize(2*n)
        var filtered=0.0
        for j in range(n):
            var f=float(j)/n
            filtered=lerpf(filtered,rng.randf_range(-1,1),.42)
            var a=lerpf(sin(TAU*cfg[2]*j/22050*(1.0-.45*f)),filtered,cfg[3])
            bytes.encode_s16(2*j,int(17200*a*pow(1-f,2.5)))
        audio.data=bytes
        sounds[cfg[0]]=audio

func sound(key):
    if testing:return
    var s=AudioStreamPlayer.new()
    actors.add_child(s)
    s.stream=sounds[key]
    s.volume_db=-13 if key=="fire" else -10
    s.pitch_scale=randf_range(.93,1.06)
    s.finished.connect(s.queue_free)
    s.play()


func reset():
    enemies.clear()
    missiles.clear()
    effects.clear()
    for child in actors.get_children():
        actors.remove_child(child)
        child.queue_free()
    mech.position=HOME
    mech.rotation=Vector3.ZERO
    cursor=AIM_START
    elapsed=0
    wave=1
    hp=8
    score=0
    rockets=3
    cooldown=0
    reload=0
    hurt=0
    hit=0
    spin=0
    gait=0
    fire_cd=0
    flash.light_energy=0
    firing=false
    pending=0
    spawn_timer=0
    last_wave=0.
    shot_count=0
    hud.visible=true
    for part in [gun,launch,torso,rotor]:part.rotation=Vector3.ZERO
    move_player(0,Vector2.ZERO)

func preview():
    reset()
    mode="preview"
    Input.mouse_mode=Input.MOUSE_MODE_VISIBLE
    for i in range(25):
        spawn(LANES[i%7],.11+i*.224)
    for q in [[-3,7.32],[3,7.44],[2,6.39],[-2,6.11],[0,7.77],[1,6.42],[-1,7.05],[-3,8.38],[3,8.77],[2,7.16],[-2,7.42]]:
        spawn(q[0],q[1])
    hud.queue_redraw()

func aim_mode():
    # Absolute coordinates keep browser aim aligned without requesting pointer lock.
    Input.mouse_mode=Input.MOUSE_MODE_HIDDEN if OS.has_feature("web") else Input.MOUSE_MODE_CAPTURED

func begin():
    reset()
    mode="fight"
    tutorial=5.8
    if not (testing or capturing):aim_mode()
    # The first wave has already poured through the door when the player arrives.
    for i in range(15):
        spawn(LANES[i%7],.04+.337*i)
    pending=WAVES[0]-15
    spawn_timer=.21
    hud.queue_redraw()

func stop(reason):
    mode=reason
    firing=false
    flash.light_energy=0
    Input.mouse_mode=Input.MOUSE_MODE_VISIBLE
    hud.visible=true
    hud.queue_redraw()

func _notification(what):
    if what==NOTIFICATION_APPLICATION_FOCUS_OUT and mode=="fight" and not (testing or capturing):stop("paused")

func _input(e):
    if testing or capturing:return
    if e is InputEventKey and e.pressed and not e.echo:
        match e.keycode:
            KEY_R:begin()
            KEY_H:hud.visible=not hud.visible
            KEY_M:preview()
            KEY_ESCAPE:
                if mode=="fight":stop("paused")
                elif OS.has_feature("web"):preview()
                elif mode=="preview" or mode=="paused":get_tree().quit()
                else:preview()
            KEY_ENTER,KEY_W,KEY_S,KEY_A,KEY_D:
                if mode=="preview":begin()
    if e is InputEventMouseMotion and mode=="fight":
        var aim=e.position if OS.has_feature("web") else cursor+e.relative*.944
        cursor=aim.clamp(Vector2(9,9),get_viewport().get_visible_rect().size-Vector2(9,9))
    if e is InputEventMouseButton:
        if e.button_index==MOUSE_BUTTON_LEFT:
            if e.pressed and mode in ["preview","won","lost"]:
                begin()
                return
            if e.pressed and mode=="paused":
                mode="fight"
                aim_mode()
                return
            if mode=="fight":firing=e.pressed
        if e.button_index==MOUSE_BUTTON_RIGHT and e.pressed and mode=="fight":shoot_rocket()

func move_player(dt,axis):
    mech.position=Office.clamp_player(mech.position+Vector3(axis.x,0,axis.y).normalized()*dt*4.61)
    if axis.length_squared()>.01:gait+=dt*14.1
    var walk=sin(gait)*minf(axis.length(),1)
    for i in range(2):
        var phase=walk*(1 if i==0 else -1)
        var thigh=.36*phase
        var knee=maxf(phase,0)*.43
        feet[i][0].rotation.x=thigh
        feet[i][1].rotation.x=-knee
        feet[i][2].rotation.x=knee-thigh
    var shift=mech.position.z-HOME.z
    camera.position=Vector3(mech.position.x*.44+1.502,6.34+.255*shift,9.37+.863*shift)
    camera.look_at(Vector3(.15,-14.974,-50.))
    # Independent mouse aim keeps the entire doorway visible during a long burst.
    var point=aim_point()
    var delta=point-(mech.position+Vector3.UP*1.22)
    var horizontal=Vector2(delta.x,delta.z).length()
    var angle=atan2(-delta.x,-delta.z)+atan2(.65,maxf(horizontal,1.76))
    var factor=1. if dt==0 else 1.-exp(-dt*22.)
    mech.rotation.y=lerp_angle(mech.rotation.y,angle,factor)
    var aim_height=clampf(atan2(delta.y,horizontal),-1.14,.91)
    torso.rotation.x=aim_height*.24
    gun.rotation.x=aim_height*.76
    torso.position.y=1.036+absf(walk)*.037+sin(elapsed*3.3)*.006
    launch.rotation.x=.148+cooldown*.181
    spin=move_toward(spin,54.0 if firing else 0.0,dt*183.)
    rotor.rotation.z+=dt*spin

func spawn(lane,age=0.):
    var kind=2 if abs(lane)==3 else (1 if abs(lane)==2 else 0)
    var o=BUGS[kind].instantiate()
    actors.add_child(o)
    var core=o.get_child(0).get_child(0)
    var size=randf_range(1.102,1.328)
    o.scale=Vector3.ONE*size
    o.rotation.y=PI
    var unit={"obj":o,"core":core,"camera":camera,"lane":lane,
        "path":Office.route(lane,randf_range(-1,1)),"step":1,"time":age,
        "phase":randf()*TAU,"life":3 if kind==0 else 2,"size":size,
        "speed":randf_range(.91,1.09)*(.945+wave*.084)}
    enemies.append(unit)
    Office.pose(unit)
    return unit

func focus_point(e):
    return e.core.global_position

func aim(assist=0.):
    var best=INF
    var picked=null
    for e in enemies:
        var p=focus_point(e)
        var range_to=camera.position.distance_to(p)
        var pixels=camera.unproject_position(p).distance_to(cursor)
        var radius=(.398*e.size*770./range_to)+8.5+assist
        if pixels>radius:continue
        var weight=pixels/radius+.0014*range_to
        if weight<best:
            picked=e
            best=weight
    return picked

func aim_point():
    var target=aim()
    if target!=null:return focus_point(target)
    var dir=camera.project_ray_normal(cursor)
    var depth=55./maxf(-dir.z,.1)
    if dir.y<-.01:
        depth=minf(depth,(-7.742-camera.position.y)/dir.y)
        var desk_depth=(.04-camera.position.y)/dir.y
        if (camera.position+dir*desk_depth).z>-.54:depth=desk_depth
    return camera.position+dir*depth

func material(c):
    if not materials.has(c):
        var mat=StandardMaterial3D.new()
        mat.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED
        mat.albedo_color=c
        materials[c]=mat
    return materials[c]

func burst(a,b,width,c,duration,velocity=Vector3.ZERO):
    var o=MeshInstance3D.new()
    o.mesh=cube
    o.material_override=material(c)
    o.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    actors.add_child(o)
    o.position=(a+b)*.5
    if a.distance_squared_to(b)>.00001:o.look_at(b,Vector3.RIGHT if absf((a-b).normalized().y)>.97 else Vector3.UP)
    var scale_start=Vector3(width,width,maxf(.019,a.distance_to(b)))
    o.scale=scale_start
    effects.append([o,duration,duration,scale_start,velocity])

func confetti(p,n,tint):
    for i in range(n):
        var v=Vector3(randf_range(-1.,1.),randf_range(-.43,1.),randf_range(-1.,1.))
        var a=p+v*.139
        burst(a,a+v*.115,randf_range(.05,.17),tint,randf_range(.146,.367),v*3.593)

func remove_enemy(e,credit):
    if not enemies.has(e):return
    if credit:
        score+=1
        sound("pop")
    confetti(focus_point(e),8,Color("db7857"))
    confetti(focus_point(e),4,Color("ffbc58"))
    enemies.erase(e)
    e.obj.queue_free()

func shoot():
    shot_count+=1
    var target=aim()
    var point=aim_point()
    var m=muzzle.global_position
    if target!=null:
        point=focus_point(target)
        target.life-=1
        hit=.111
        if target.life<=0:remove_enemy(target,true)
    var dist=m.distance_to(point)
    var dir=(point-m).normalized()
    flash.light_energy=4.7
    var hot=Color(1.95,1.51,.468)
    burst(m,m+dir*.61,.175,hot,.046)
    for i in range(7):
        var v=Vector3(randf_range(-.39,.39),randf_range(-.37,.37),randf_range(-.19,.19))
        burst(m,m+dir*.341+v,.064,Color(1.94,.612,.03),.056)
    # Separated tracer dashes leave the paper silhouettes readable, even at 24 shots/s.
    var length=clampf(dist*.113,.43,2.49)
    var start=.48+fmod(shot_count*.681,1.)*length
    while start<dist:
        var a=m+dir*start
        burst(a,a+dir*minf(length*.71,dist-start),clampf(.061+start*.002,.061,.18),hot,.061,dir*6.7)
        start+=length*1.694
    if shot_count%2==0:sound("fire")

func shoot_rocket():
    if rockets<=0 or cooldown>0:return
    cooldown=.33
    rockets-=1
    sound("rocket")
    var o=MISSILE.instantiate()
    actors.add_child(o)
    var start=socket.global_position
    var target=aim(109)
    var goal=focus_point(target) if target!=null else aim_point()
    o.position=start
    o.scale=Vector3.ONE*1.65
    missiles.append({"obj":o,"t":0.,"start":start,"goal":goal,"enemy":target,"duration":clampf(start.distance_to(goal)/49.,.276,.89)})

func advance_missile(m,dt):
    var o=m.obj
    if m.enemy!=null and enemies.has(m.enemy):m.goal=focus_point(m.enemy)
    m.t=minf(1,m.t+dt/m.duration)
    var before=o.position
    o.position=m.start.lerp(m.goal,m.t)+Vector3.UP*11.18*m.t*(1.-m.t)
    if o.position.distance_squared_to(before)>.0001:
        o.look_at(o.position+(o.position-before))
        burst(before,o.position,.107,Color("fff0c1"),.157)
    if m.t>=1:
        for e in enemies.duplicate():
            if focus_point(e).distance_to(m.goal)<5.27:remove_enemy(e,true)
        confetti(m.goal,28,Color("ffac33"))
        for i in range(16):
            var ray=Vector3(cos(i*TAU/16),.34,sin(i*TAU/16))
            burst(m.goal+ray*.6,m.goal+ray*1.61,.101,Color(2.,.92,.2),.241,ray*11.8)
        missiles.erase(m)
        o.queue_free()

func simulate(dt,axis):
    elapsed+=dt
    tutorial-=dt
    move_player(dt,axis)
    hurt=maxf(0,hurt-dt)
    hit=maxf(0,hit-dt)
    last_wave=maxf(0,last_wave-dt)
    flash.light_energy=maxf(0,flash.light_energy-dt*138)
    cooldown=maxf(0,cooldown-dt)
    if rockets<3:
        reload+=dt
        if reload>=2.48:
            reload=0
            rockets+=1
    fire_cd-=dt
    if firing:
        while fire_cd<=0:
            shoot()
            fire_cd+=SHOT_TIME
    else:fire_cd=maxf(fire_cd,0.)
    for i in range(effects.size()-1,-1,-1):
        var fx=effects[i]
        fx[1]-=dt
        if fx[1]<=0:
            fx[0].queue_free()
            effects.remove_at(i)
        else:
            fx[0].position+=fx[4]*dt
            fx[0].scale=fx[3]*Vector3(fx[1]/fx[2],fx[1]/fx[2],1)
    for m in missiles.duplicate():advance_missile(m,dt)
    for e in enemies.duplicate():
        e.time+=dt*e.speed
        if Office.pose(e):
            sound("alarm")
            hurt=.38
            hp-=1
            remove_enemy(e,false)
            if hp<=0:
                stop("lost")
                return
    spawn_timer-=dt
    if pending>0 and spawn_timer<=0:
        var batch=mini(pending,2+int(wave>1)+int(wave==3))
        var start=randi()%7
        for j in range(batch):spawn(LANES[(start+2*j)%7])
        pending-=batch
        spawn_timer=randf_range(.679,1.014)
    elif pending==0 and enemies.is_empty():
        if wave==WAVES.size():stop("won")
        else:
            wave+=1
            pending=WAVES[wave-1]
            spawn_timer=.316
            rockets=3
            reload=0
            last_wave=1.73
    hud.queue_redraw()

func _process(dt):
    if testing or capturing:return
    if mode=="fight":
        var axis=Vector2(int(Input.is_key_pressed(KEY_D))-int(Input.is_key_pressed(KEY_A)),int(Input.is_key_pressed(KEY_S))-int(Input.is_key_pressed(KEY_W)))
        simulate(minf(dt,.0667),axis)

func save_frame(title):
    hud.queue_redraw()
    for i in range(5):await get_tree().process_frame
    var path=ProjectSettings.globalize_path("res://../build/"+title+".png")
    var err=get_viewport().get_texture().get_image().save_png(path)
    print("Captured ",title," ",err)

func take_pictures():
    await save_frame("Door")
    begin()
    await save_frame("Entrance")
    for i in range(221):
        simulate(1./60.,Vector2.ZERO)
        if i%21==0:await get_tree().process_frame
    firing=true
    cursor=camera.unproject_position(focus_point(enemies[-3]))
    fire_cd=0.
    shoot_rocket()
    for i in range(16):simulate(1./60.,Vector2.ZERO)
    cursor=camera.unproject_position(focus_point(enemies[-7]))
    move_player(0,Vector2.ZERO)
    shoot()
    await save_frame("Barrage")
    for i in range(93):simulate(1./60.,Vector2.ZERO)
    cursor=camera.unproject_position(focus_point(enemies[2]))
    shoot()
    await save_frame("Close")
    begin()
    move_player(3,Vector2.LEFT)
    await save_frame("LeftLimit")
    move_player(4,Vector2(1,1))
    await save_frame("RightLimit")
    get_tree().quit()

func verify(condition,info):
    if not condition:
        test_failed=true
        push_error("FAIL "+info)
    else:print("PASS ",info)

func run_test():
    begin()
    verify(Office.ENTRANCE.z<-49 and camera.is_position_in_frustum(Office.ENTRANCE),"Visible distant entry")
    var height=camera.unproject_position(mech.position).y-camera.unproject_position(mech.position+Vector3.UP*2.09).y
    verify(height<get_viewport().get_visible_rect().size.y*.32,"Mech occupies under 32 percent of screen height")
    for axis in [Vector2(-1,-1),Vector2(1,-1),Vector2(1,1),Vector2(-1,1)]:
        move_player(8.,axis)
        verify(mech.position==Office.clamp_player(mech.position) and camera.is_position_in_frustum(mech.position),"Desktop bounds "+str(mech.position))
        for lane in LANES:
            var enemy=spawn(lane)
            var seen=[]
            var inside=true
            for j in range(225):
                enemy.time=j*.05
                var done=Office.pose(enemy)
                if not camera.is_position_in_frustum(focus_point(enemy)):
                    if inside:print("Out of frame ",focus_point(enemy))
                    inside=false
                seen.append(enemy.path[enemy.step][3])
                if done:break
            verify(inside and Office.JUMP in seen and Office.DESK in seen and (abs(lane)!=3 or Office.CLIMB in seen),"Door to desktop, lane "+str(lane))
    begin()
    firing=true
    for i in range(60):simulate(1./60.,Vector2.ZERO)
    verify(shot_count>=24 and spin>45.,"Sustained Gatling fire")
    shoot_rocket()
    verify(rockets==2 and missiles.size()==1,"Missile socket")
    begin()
    verify(score==0 and hp==8 and missiles.is_empty() and effects.is_empty() and not firing,"Restart")
    for i in range(650):
        simulate(.03,Vector2.ZERO)
        if mode!="fight":break
    verify(mode=="lost","Breaches drain shields")
    begin()
    firing=true
    for i in range(4600):
        if not enemies.is_empty():
            var priority=enemies[0]
            for e in enemies:
                if e.time>priority.time:priority=e
            cursor=camera.unproject_position(focus_point(priority))
            if rockets==3 and enemies.size()>=6:shoot_rocket()
        simulate(.025,Vector2.ZERO)
        if i%36==0:await get_tree().process_frame
        if mode!="fight":break
    print("Wave ",wave," / removed ",score," / HP ",hp)
    verify(mode=="won" and wave==3 and score==195,"All three waves")
    get_tree().quit(1 if test_failed else 0)
