"""Wide playfield for the desk defense build. Y increases toward the hall."""
load('props')
# Reuse the three pull-out drawers from the original desk.
exec(Path(__file__).with_name('office.py').read_text(encoding='utf-8').split("room=start('Office')")[0],globals())
room=start('LongOffice'); shell=pivot('OfficeInterior')
floor=-7.85
mat('rug','46817F');mat('edge','79A79A');mat('oak2','CA905B');mat('oak3','DEA16B')
mat('hall','FFD69B',glow=.7);mat('hall2','FFE0BB',glow=1.1);mat('shadow','693D31')
mat('sea','235360');mat('green2','256665')
# Planks and central runner stop below the open door.
for i in range(-12,13):
    cub('Maple floorboard',(i*2.52,20,floor-.105),(2.518,80,.21),random.choice(['oak2','oak3','oak']),.011)
for a in [-1,1]:
    cub('Plaster wall',(a*30,18,5.37),(.4,72,26.62),'wall')
    cub('Base molding',(a*29.68,18,-7.21),(.29,72,1.283),'ivory')
cub('Ceiling',(0,20,18.76),(60,79,.32),'milk')
cub('Rear wall',(0,-17,5.42),(60,.35,26.81),'wall')
cub('Runner',(0,24,-7.802),(17.81,32,.088),'rug',.033)
for a in [-1,1]:
    for d in [.31,.56]:
        cub('Woven trim',(a*(8.9-d),24,-7.745),(.102,31.26,.02),'sand')
        cub('Woven trim',(0,24+a*(16-d),-7.744),(17.25,.087,.016),'sand')
    for i in range(26):
        cub('Fringe',(-8.41+i*.67,24+a*16.18,-7.811),(.231,.44,.037),'ivory',.007)
    for i in range(17):
        cub('Stitch',(a*7.878,10+i*1.752,-7.747),(.409,.409,.019),'edge',0,(0,0,.7854))
# A real opening through to a bright hall. Door hinges are on the right.
entrance=pivot('Entrance',(0,50,0),shell)
for a in [-1,1]:
    cub('Door wall',(a*17.463,50,5.48),(25.073,.495,26.7),'wall')
    cub('Wainscot',(a*17.47,49.69,-4.756),(25.066,.183,6.204),'sage')
    cub('Skirting',(a*17.68,49.49,-7.271),(24.64,.33,1.15),'ivory')
    cub('Dado',(a*17.68,49.49,-1.631),(24.64,.341,.249),'ice')
    for i in range(7):cub('Panel join',(a*(7.33+i*3.56),49.526,-4.134),(.091,.151,5.041),'mint')
    cub('Door trim',(a*5.21,49.549,2.268),(.662,.619,20.246),'milk',.046)
    cub('Trim bead',(a*5.47,49.183,2.268),(.122,.149,20.24),'ivory',.014)
cub('Lintel',(0,50,15.213),(10.12,.531,7.06),'wall')
cub('Door frame',(0,49.5,12.155),(11.435,.74,.769),'milk',.055)
cub('Hall floor',(0,55,-7.827),(12,10.41,.081),'kraft')
cub('Hall light',(0,59.93,2.237),(21,.2,26.81),'hall')
for x in [-5,0,5]:
    cub('Hall glass',(x,59.696,4.27),(4.601,.082,12.61),'hall2')
cub('Threshold',(0,49.466,-7.781),(10,.81,.129),'gold',.032)
door=pivot('HingedDoor',(4.85,49.661,-7.81),entrance)
cub('Birch door',(-.023,49.67,2.117),(9.754,.382,19.855),'oak',.066)
for z,h in [(-3.05,6.8),(6.061,9.471)]:
    for x in [-2.044,2.044]:
        cub('Inset',(x,49.412,z),(3.461,.162,h),'walnut',.036)
        cub('Recessed panel',(x,49.311,z),(3.183,.146,h-.321),'endgrain',.046)
cub('Lock plate',(-4.054,49.426,1.41),(.717,.235,1.74),'shadow',.049)
cyl('Handle boss',(-4.054,49.054,1.524),.317,.62,'gold','Y')
cub('Door lever',(-3.437,48.758,1.524),(1.626,.283,.326),'gold',.071)
door.rotation_euler.z=1.192
# Hotkey-friendly oblique pivots must be preserved during export.
use(entrance)
cub('Light switch',(-7.018,49.626,2.441),(1.255,.172,1.937),'ivory',.059)
cub('Switch',(-7.018,49.498,2.441),(.51,.136,.931),'milk',.037)
# Side windows, wall art and cork board.
use(pivot('WestWindow',(-29,29,0),shell))
for y in [11.5,23.4,35.3]:
    cub('Window',(-29.566,y,6.13),(.16,11.52,16.4),'sky')
    for h in [-2.136,6.61,14.28]:cub('Window rail',(-29.22,y,h),(.4,11.99,.336),'milk')
    for u in [-5.794,0,5.794]:cub('Window stile',(-29.215,y+u,6.12),(.41,.393,16.74),'milk')
    cub('Windowsill',(-28.775,y,-2.18),(1.422,12.005,.406),'ivory',.037)
use(pivot('Wall details',(0,49,0),shell))
cub('Pinboard',(-16.31,49.333,5.193),(12.82,.45,8.209),'ivory',.091)
cub('Cork',(-16.31,49.055,5.193),(12.23,.211,7.633),'card',.053)
for i in range(8):
    p=V((-20.68+2.892*(i%4),48.905,3.624+3.179*(i//4)))
    cub('Note',p,(2.151,.033,2.457),['paper','lemon','ice','coral','teal','milk','honey','ivory'][i],.004,(0,sin(i*3.7)*.202,0))
    cyl('Push pin',p+V((0,-.088,.944)),.113,.161,'brick','Y',9)
for i in range(2):
    x=9.14+5.22*i
    cub('Print frame',(x,49.474,6.465),(4.611,.39,6.822),'walnut',.07)
    cub('Mat',(x,49.204,6.465),(4.278,.227,6.489),'paper',.037)
    cyl('Sun',(x,49.05,7.4),1.201,.1,['ochre','coral'][i],'Y',24)
    plate('Hills',[(x-1.76,3.62),(x+1.76,3.62),(x+1.76,6.161),(x+.442,5.34),(x-.859,6.791),(x-1.76,6.214)],48.974,.03,'sage')
# Study area along left side.
use(pivot('Study',(-16,33,0),shell))
cub('Study top',(-17.196,34.9,-.59),(16.3,7.1,.45),'kraft',.077)
for x in [-24.2,-10.172]:
    for y in [32.411,37.343]:cub('Pine leg',(x,y,-4.332),(.534,.59,7.111),'card',.023)
cub('Apron',(-17.196,31.926,-1.321),(14.5,.175,1.592),'card')
monitor(-18.96,36.41);pencils(-13.123,33.31,-.37);lamp(-10.653,34.071,-.37)
plant(-23.79,34,-.37,1.48)
cub('Side pedestal',(-14.712,35.231,-4.076),(4.714,5.945,7.54),'card',.052)
for j in range(3):
    z=-1.765-2.35*j
    cub('File drawer',(-14.712,32.192,z),(4.539,.225,2.213),'endgrain',.043)
    cub('File handle',(-14.712,31.985,z+.119),(1.47,.24,.196),'nickel',.039)
# Book storage at right, lit from the window.
use(pivot('Library',(19,34,0),shell))
for x in [15.572,22.628,29.68]:
    cub('Shelving',(x,35,2.138),(.356,5.291,19.92),'sage',.05)
cub('Shelf back',(22.622,37.56,2.11),(14.387,.2,19.799),'green2')
for j in range(6):
    z=-7.723+3.927*j
    cub('Shelf',(22.621,34.88,z),(14.552,5.391,.288),'oak',.041)
    if j<5:
        books(15.91,33.643,z+.149,7,1.374)
        storage(20.951,33.917,z+.149,2.656,2.41,'mint' if j%2 else 'card')
        if j%2==0:books(23.066,33.62,z+.149,12,1.443)
        else:storage(26,34.25,z+.149,5.292,2.821,'sage')
plant(16.84,32.91,12.1,1.196,True)
plant(11.545,42.66,floor,3.052)
plant(-12.138,23.411,floor,2.196)
storage(14.15,20.366,floor,5.941,3.55,'sage')
storage(16.026,19.429,-4.296,3.55,1.989,'card')
storage(18.755,14.67,floor,5.099,2.868,'sand')

# Chairs sit turned sideways to leave the footrests and seat tops in view.
def chair(x,y,sign,label):
    use(pivot(label,(x,y,0),shell))
    for i in range(5):
        a=2*pi*i/5
        q=V((x,y,-7.083));p=q+V((2.908*cos(a),2.908*sin(a),-.281))
        rod('Spoke',q,p,.164,'steel',9)
        cyl('Caster',p-V((0,0,.174)),.332,.389,'charcoal','X',10)
    cyl('Gas spring',(x,y,-5.039),.257,4.319,'nickel')
    cyl('Lift column',(x,y,-5.872),.389,2.579,'charcoal')
    hull('Seat pan',[(x,y,-3.441,4.825,4.914,.414),(x,y,-3.124,5.637,5.838,.644)],'marine',.038)
    hull('Seat',[(x,y,-3.114,5.669,5.86,.638),(x,y,-2.803,5.804,5.962,.786),(x,y,-2.347,5.473,5.696,.825)],'teal',.068)
    hull('Piping',[(x,y,-2.852,5.804,5.951,.777),(x,y,-2.779,5.842,5.977,.794)],'ice',.008)
    for side in [-1,1]:
        rod('Back strut',(x+sign*2,y+side*1.876,-3.16),(x+sign*3.256,y+side*1.876,1.253),.182,'charcoal')
    hull('Curved back',[(x+sign*3.06,y,-1.984,.527,5.108,.204),(x+sign*3.45,y,3.486,.821,5.719,.338),(x+sign*3.42,y,4.19,.742,4.996,.339)],'sea',.077)
    hull('Chair cushion',[(x+sign*2.721,y,-1.309,.327,4.691,.147),(x+sign*3.074,y,3.608,.61,5.233,.279)],'teal',.068)
    for i in range(4):cub('Quilt seam',(x+sign*(2.609+.051*i),y,-.594+1.001*i),(.066,4.584,.045),'green2',.008)
    for sy in [-1,1]:
        rod('Arm support',(x+sign*1.46,y+sy*2.68,-3.01),(x+sign*1.46,y+sy*2.939,-.477),.152,'steel')
        cham('Arm pad',(x+sign*1.114,y+sy*2.953,-.439),(3.34,.537,.42),'marine',.131,.048)
chair(-6.95,13.05,-1,'LeftChair')
chair(8.26,15.12,1,'RightChair')
for x,y in [(-6.88,18.117),(8.13,20.3)]:
    storage(x,y,floor,4.04,2.222,'card')
    cub('Stack of reports',(x,y,-5.512),(3.732,2.771,.222),'ivory',.012)
    cub('Folder',(x,y,-5.369),(3.76,2.82,.062),'lemon',.009)
# Desk, drawers, monitor and life-size stationery frame the lower corners.
desk=pivot('Battlestation',(0,0,0),shell)
cub('Desktop',(-1.345,-3.624,-.219),(19.11,8.328,.438),'oak',.061)
cub('Kraft veneer',(-1.345,-3.624,-.038),(19.116,8.34,.078),'kraft',.018)
cub('Front ply',(-1.345,.528,-.145),(19.04,.046,.133),'endgrain',.008)
for x in (-10.167,-.81,4.236,7.764):cub('Pedestal',(x,-3.794,-4.135),(.258,7.768,7.402),'card',.02)
cub('Cabinet',(1.704,-3.762,-5.737),(4.926,7.661,4.198),'oak',.025)
cub('Bottom drawer',(1.704,.111,-5.713),(4.829,.182,3.812),'card')
handle(1.704,.213,-4.834,1.476)
cub('Drawer block',(1.704,-6.983,-2.113),(4.892,1.188,3.416),'walnut')
drawers(True)
use(pivot('Station',(-6,0,0),desk))
monitor(-9.545,-.622);keyboard(-7.14,-4.32);mug(-5.629,-1.317,.003)
pencils(7.741,-.728,0)
for i in range(3):cub('Sketchbook',(6.874,-3.432,.121+i*.246),(2.577,2.121,.226),['coral','milk','teal'][i],.017,(0,0,.087*i))
binder(5.093,-1.434,.01,1.017)
for i in range(3):cub('Memo',(5.367,-2.349,.061+i*.069),(1.08,.91,.069),['lemon','milk','lemon'][i],.01,(0,0,-.087*i))
use(pivot('UsbRoutes',(0,0,0),desk))
# Cables cast from the two chair backs to the workstation, then down into the gap.
for s in [-1,1]:
    x,y=(-6.95,13.05) if s==-1 else (8.26,15.12)
    xx=-3.207 if s==-1 else 5.327
    path=[(xx+.399*s,-1.13,.189),(xx,-.188,.163),(xx,.768,.087),
        (xx+s*.156,2.639,-.656),(xx+s*.424,5.353,-1.739),
        (x-s*1.677,y-3.084,-1.973),(x-s*1.349,y-.271,-2.222)]
    wire('Teal climbing cable',path,.148,'aqua',12,8)
    cham('USB plug',(xx+.388*s,-1.155,.224),(.602,.798,.402),'teal',.062,.016)
    cub('Terminal',(xx+.388*s,-1.74,.211),(.519,.441,.211),'nickel')
    for j in [-1,1]:cub('Contact hole',(xx+.388*s+j*.127,-1.774,.321),(.072,.098,.017),'black',.002)
    for k in range(3):cub('Plug rib',(xx+.388*s,-1.172+k*.107,.438),(.321,.042,.027),'ice',.002)
    rod('Cable ferrule',path[-1],(path[-1][0],y+.07,-2.209),.221,'teal')
    # A free-hanging lead and a recognizable connector, below the chair arm.
    usb([(x+s*2.76,y+.771,2.99),(x+s*2.34,y-.85,3.197),(x+s*1.631,y-1.169,1.674),(x+s*1.161,y-1.265,.58),(x+s*.824,y-1.405,-.616)])
switch(collection('Door defense',True))
inst(room,'Sunroom',(0,0,0))
inst(fighter,'Guardian',(-1.71,-1.15,0),-.188)
for j,(x,y,z) in enumerate([(-6.671,13.48,-2.34),(7.8,13.74,-2.34),(1.23,4.34,-1.532),(2.139,7.481,-2.53),(-3.62,4.2,-1.22),(5.91,5.18,-1.6),(-4.93,20.3,-7.64),(2.91,27.61,-7.64)]):
    inst(bugs[j%3],'Breach',(x,y,z),pi,1.28)
light('Window',(-18,20,12),(0,13,-4),5200,16,'FFF0CA')
light('Worklight',(1,-4,8),(0,4,0),1080,7,'FFEBCC')
light('Fill',(12,28,12),(0,38,-3),4310,13,'D3EDFF')
light('Hall lamp',(0,48,5),(0,39,0),1870,8,'FFE5A8')
camera('Desk camera',(.75,-9.37,6.34),(.15,50,-14.974),18.26)
if 'save' in args:
    for part in [room,fighter,*bugs,missile]:
        st=bpy.data.scenes.new('Edit - '+part.name)
        st.collection.children.link(part)
        st.world=scene.world
    scene.render.resolution_x=1920;scene.render.resolution_y=1080;scene.cycles.samples=36
    scene.name='01 - Door defense'
    scene.render.filepath='//renders/LongOffice.png'
    save('Office Defense')
