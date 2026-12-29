load('props')
def usb(path,plug=True):
    wire('Braided USB lead',path,.088,'teal',12,9)
    q=V(path[-1]);d=(q-V(path[-2])).normalized()
    rot=(-d).to_track_quat('Z','Y') @ Euler((0,0,pi-.05)).to_quaternion()
    def box(n,x,y,z,dims,m,b=.008):
        cub(n,q+rot@V((x,y,z)),dims,m,b,rot)
    if plug:
        for i in range(4):
            rod('Strain relief',q+d*i*.05,q+d*(i*.05+.043),.119+.009*i,'aqua',12)
        box('Plug',0,0,-.414,(.454,.239,.546),'teal',.034)
        box('USB sleeve',0,0,-.833,(.387,.161,.341),'nickel')
        for i in [-1,1]:
            box('Terminal',i*.088,-.084,-.818,(.067,.008,.074),'black')
        box('Mouth',0,0,-1.008,(.314,.114,.017),'charcoal')
        box('USB label',0,-.122,-.412,(.029,.012,.309),'ivory')
        for i in [-1,1]:
            wire('Fork',[q+rot@V(p) for p in [(0,-.129,-.36-.043*i),(.091*i,-.129,-.41-.043*i),(.091*i,-.129,-.484-.043*i)]],.013,'ivory',6)
            box('Fork tip',.091*i,-.13,-.484-.043*i,(.052,.018,.052),'ivory')
def drawers(long=False):
    for j in range(3):
        x=1.736;w=4.576;y=2.386+j*1.96;z=-.594-j*1.109
        if long:
            y=3.16+j*2.855
            z=-.525-j*.976
        use(pivot('Drawer_'+str(j+1),(x,y,z),desk))
        cub('Drawer base',(x,y-3.248,z-.852),(w,6.46,.116),'card',.014)
        cub('Drawer front',(x,y,z-.46),(w+.098,.143,.913),'endgrain',.021)
        handle(x,y+.076,z-.412,1.46)
        for a in [-1,1]:
            if long:
                cub('Slide rail',(x+a*2.159,(y-1.06)/2,z-.716),(.184,y+1.,.176),'steel',.018)
            cub('Drawer side',(x+a*(w/2-.064),y-3.28,z-.459),(.129,6.45,.766),'oak',.015)
            cub('Paper edge',(x+a*(w/2-.064),y-3.28,z-.069),(.139,6.45,.022),'kraft',.005)
            for k in range(4):cub('Box joint',(x+a*(w/2+.039),y-.055,z-.139-k*.214),(.032,.2,.116),'card',.003)
        cub('Document block',(x,y-1.45,z-.554),(w-.452,2.691,.504),'sand')
        for i in range(8):
            m='paper' if i%3 else ['lemon','ice','coral'][j]
            cub('Sheet',(x+random.uniform(-.076,.076),y-1.323+random.uniform(-.093,.093),z-.294+i*.031),(w-.615,2.24,.029),m,.003,(0,0,random.uniform(-.064,.064)))
        binder(x+(-1 if j==1 else 1)*1.467,y-.6,z-.065,1.174)
        if long:
            cub('File tab',(x+.21,y-1.247,z-.055),(3.452,1.893,.06),['paper','aqua','honey'][j],.006,(0,0,.061))
            cub('Folder label',(x+.396,y-1.43,z-.016),(1.446,.342,.015),'ivory',.003)
        for i in range(3):
            cub('Memo pad',(x+(1 if j==1 else -1)*1.263,y-.682,z-.016+i*.062),(.821,.714,.069),['lemon','ivory','lemon'][i],.009,(0,0,.093*i))
    use(desk)
room=start('Office');shell=pivot('Room')
cub('Oak floor',(0,0,-7.986),(38.1,33.28,.261),'floor')
for i in range(-13,14):cub('Plank seam',(1.39*i,0,-7.847),(.016,33.27,.009),'walnut',0)
for a in [-1,1]:
    cub('Side wall',(a*19,0,4.23),(.36,33.21,24.462),'wall')
    cub('Skirting',(a*18.78,0,-7.446),(.172,33.196,.849),'ivory')
cub('Back wall',(0,-16.49,4.23),(38,.42,24.462),'wall')
cub('Ceiling',(0,0,16.513),(38,33.24,.21),'milk')
# Window facing the player, layered foliage in the garden outside.
for x,w in [(-15,8),(10,18)]:cub('Window wall',(x,15,4.23),(w,.328,24.462),'wall')
cub('Below window',(-5,15,-4.325),(12,.328,7.291),'wall')
cub('Lintel',(-5,15,13.29),(12,.328,6.547),'wall')
cub('Sky',(-5,30,7.943),(55,.16,35),'sky',0).visible_shadow=False
for x in [-11,-5,1]:cub('Window sash',(x,14.882,4.679),(.338,.49,10.836),'milk',.041)
for z in [-.684,4.672,10.036]:cub('Sash rail',(-5,14.867,z),(12.49,.489,.302),'milk',.038)
cub('Sill',(-5,14.527,-.719),(12.979,1.349,.41),'ivory',.054)
for i in range(57):
    x=random.uniform(-18,5);y=random.uniform(17,23);z=random.uniform(-2,.844)+.041*(x+6)**2
    r=random.uniform(.435,1.486)
    cyl('Paper garden',(x,y,z),r,.271,random.choice(['leaf','lime','sage','olive']),'Y',9,.039).visible_shadow=False
# Enclosed storage and chair make the room usable from other camera angles.
use(pivot('Bookcase',(8.7,6,0),shell))
for x in (5.85,12.62):
    cub('Bookcase side',(x,7.31,1.046),(.272,3.46,17.76),'sage',.038)
cub('Backing',(9.22,9,1.046),(6.68,.19,17.69),'mint')
for i in range(6):
    z=-7.56+i*3.32
    cub('Shelf',(9.227,7.211,z),(6.918,3.677,.207),'oak',.034)
    if i%2:
        books(6.105,6.424,z+.104,9,1.176)
        storage(10.83,6.817,z+.105,2.622,1.751,'sage')
    else:
        storage(7.822,6.882,z+.106,2.997,1.646,'card')
        books(9.64,6.644,z+.105,7,1.113)
plant(6.37,6.383,9.154,1.31,True)
plant(7.59,5.323,2.55,.784,True)
cub('Plant shelf',(7.4,5.401,2.39),(4.46,2.07,.32),'oak')
use(pivot('Writing table',(-1.6,10.86,0),shell))
cub('Worktop',(-2.213,11.185,-.633),(13.94,4.04,.332),'sand',.044)
for x in (-8.552,4.06):
    for y in (9.706,12.668):cub('Leg',(x,y,-4.3),(.39,.39,7.058),'oak',.028)
    cub('Apron',(x,11.186,-1.3),(.2,3.419,1.134),'card')
pencils(-.053,10.423,-.465);lamp(2.844,11.121,-.465);plant(-6.995,11.714,-.465,1.331)
for i in range(3):
    cub('Sketchbook',(-3.365,10.366,-.354+.22*i),(2.619,1.807,.21),['ice','card','ivory'][i],.014,(0,0,.13*i))
for i in range(2):
    cub('Picture frame',(3.536+1.841*i,14.644,3.793-i*.893),(1.577,.184,2.131),'oak',.013)
    cub('Mount',(3.536+1.841*i,14.536,3.793-i*.893),(1.431,.059,2.001),'ivory')
    cyl('Printed sun',(3.536+1.841*i,14.493,3.953-i*.893),.489,.029,['coral','teal'][i],'Y',21)
for i in range(2):
    z=2.42+4.16*i
    cub('Wall shelf',(-5,-15.233,z),(16.66,2.144,.217),'oak')
    plant(-11.94,-15.073,z+.11,1.065,i==1)
    books(-9.942,-15.19,z+.11,11,1.27)
    storage(-3.463,-15.141,z+.11,3.147,1.624,'sage')
    storage(.31,-15.141,z+.11,3.147,2.001,'sand')
cham('Chair back',(-4,-11.56,.25),(5.184,.579,6.605),'marine',.69,.078)
cham('Chair seat',(-4,-9.69,-2.356),(5.141,4.32,.686),'teal',.311,.093)
cyl('Chair post',(-4,-9.696,-4.92),.276,4.717,'steel')
for i in range(5):
    q=V((-4,-9.696,-7.189));end=q+V((cos(i*1.256)*2.42,sin(i*1.256)*2.42,-.256))
    rod('Spoke',q,end,.146,'charcoal');cyl('Caster',end-V((0,0,.158)),.253,.259,'black','X')
desk=pivot('Battlestation',(0,0,0),shell)
cub('Desktop',(-3.141,-3.624,-.219),(15.138,8.328,.438),'oak',.061)
cub('Kraft veneer',(-3.141,-3.624,-.038),(15.143,8.34,.078),'kraft',.018)
cub('Bottom skin',(-3.141,-3.624,-.411),(15.127,8.328,.062),'card',.011)
for x in (-10.167,-.81,4.236):cub('Pedestal',(x,-3.794,-4.135),(.258,7.768,7.402),'card',.02)
cub('Cabinet', (1.704,-3.762,-5.737),(4.926,7.661,4.198),'oak',.025)
cub('Bottom drawer',(1.704,.111,-5.713),(4.829,.182,3.812),'card')
handle(1.704,.213,-4.834,1.476)
cub('Drawer block',(1.704,-6.983,-2.113),(4.892,1.188,3.416),'walnut')
drawers()
use(pivot('Computer',(-6,0,0),desk))
monitor(-6.665,-1.051);keyboard(-5.679,-4.432);mug(-2.453,-.619,0)
for j in range(3):
    cub('Notebook',(3.49,-5.063,.105+j*.217),(1.54,2.11,.215),['ice','ivory','teal'][j],.021,(0,0,-.073*j))
plant(-9.68,-5.921,0,.832)
cub('Writing pad',(-4.59,-6.703,.039),(2.659,1.595,.078),'teal',.022)
cub('Notepaper',(-4.59,-6.703,.103),(2.547,1.497,.053),'paper',.014)
for i in range(7):
    cub('Rule',(-4.521,-7.207+i*.163,.131),(2.091,.008,.003),'blue',0)
for i in range(9):
    ring('Binding',(-5.851,-7.324+i*.152,.089),.112,.091,.029,'gold','Y',10)
rod('Colored pencil',(-4.967,-7.206,.19),(-3.052,-6.607,.19),.063,'coral',6)
rod('Pencil point',(-4.967,-7.206,.19),(-5.189,-7.275,.19),.063,'kraft',6,.002,.003)
wire('Mouse cord',[(-1.714,-4.963,.061),(-1.455,-3.922,.061),(-2.383,-3.371,.06),(-3.609,-3.101,.043),(-4.169,-1.701,.047),(-5.802,-1.09,.213)],.032,'charcoal')
hull('Mouse',[(-1.718,-5.465,.023,.725,1.224,.209),(-1.718,-5.465,.133,.75,1.273,.21),(-1.718,-5.536,.381,.552,.856,.174)],'ivory',.039)
cyl('Scroll wheel',(-1.718,-5.166,.382),.075,.092,'teal','X')
use(pivot('Cables',(0,0,0),desk))
usb([(8.192,5.872,2.712),(6.287,4.961,2.899),(4.824,4.106,2.612),(4.04,3.751,1.657),(3.754,3.346,.749),(3.418,3.116,.132)])
usb([(-9.139,-.893,1.129),(-9.491,-.512,.874),(-9.66,.623,.156),(-9.554,1.419,-1.391),(-7.649,4.269,-2.408),(-4.038,6.771,-1.391),(-2.447,8.472,-.466),(-2.273,10.221,.143)],False)
usb([(-3.189,11.679,-.378),(-2.617,8.762,-.496),(-1.707,6.271,-2.216),(-1.396,4.914,-2.634)])
# Game-ready staging uses collection instances to share all component meshes.
switch(collection('Paper Jam',True))
inst(room,'Home office',(0,0,0))
inst(fighter,'Desk sentinel',(0,-.566,0),-.15)
placements=[(0,1.928,1.57,-.636,3.236,1.04),(1,1.37,3.3,.621,3.37,1.064),(0,.561,3.04,-1.642,3.48,.938),(1,2.697,4.558,-.666,3.31,.813),(0,1.491,5.432,-2.871,3.23,1.01),(2,3.534,3.09,.353,3.552,.916),(2,3.884,3.623,1.546,3.481,.81)]
for i,(k,x,y,z,r,s) in enumerate(placements):
    inst(bugs[k],'Invasion '+str(i),(x,y,z),r,s,.013,-.12 if i%2 else .072)
light('Window',(-5,14.11,5.546),(0,1.339,0),2380,8,'FFF3CC')
light('Top bounce',(-2,-4,7.52),(0,1,0),721,6,'FFF4DE')
light('Cool fill',(6,-1,4.135),(0,1,0),453,5,'D6F1FF')
light('Lamp glow',(1.973,10.257,1.791),(0,0,0),67,.414,'FFE4A7','POINT')
light('Sun through window',(-6.1,15,8),(0,0,0),6.4,.089,'FFE6B6','SUN')
light('Monitor glow',(-6.472,-1.611,2.511),(-5,-4,0),40,3,'69F4FF')
scene.view_settings.exposure=-.25
scene.view_settings.look='AgX - High Contrast'
shoulder=camera('Over the shoulder',(.93,-3.78,2.831),(.672,2.36,.54),27,4.404,1.25)
wide=camera('Room overview',(13.13,-11.042,9.918),(-.924,.354,.292),32,17.35,3.4)
side=camera('At the desk',(5.271,9.103,4.182),(.551,2.997,-.87),21,8.33,1.9)
if 'wide' in args:
    scene.camera=wide;render('Room',2160,1216,42)
if 'side' in args:
    scene.camera=side;render('Desk',2160,1216,42)
scene.camera=shoulder
if 'view' in args:render('Shoulder',2160,1216,52)
if 'save' in args:
    for component in [fighter,*bugs,room,missile]:
        st=bpy.data.scenes.new('Edit - '+component.name)
        st.collection.children.link(component)
        st.world=scene.world
    scene.name='01 - Paper Jam'
    scene.render.resolution_x=2160;scene.render.resolution_y=1216;scene.cycles.samples=48
    scene.render.filepath='//renders/Shoulder.png'
    save('Paper Jam')
