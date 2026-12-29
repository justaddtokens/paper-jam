def missile_body():
    c=start('Missile');pivot('PaperDart')
    cyl('Rolled casing',(0,0,0),.062,.46,'milk','Y',10)
    cyl('Nose band',(0,.21,0),.064,.035,'brick','Y',10)
    rod('Scarlet nose',(0,.23,0),(0,.387,0),.064,'red',10,0,.006)
    for i in range(4):
        angle=i*pi/2
        x,z=cos(angle),sin(angle)
        loft('Stabilizer',[[(a*x-s*z,b,a*z+s*x) for a,b in [(.04,-.24),(.14,-.29),(.14,-.22),(.04,-.095)]] for s in [-.008,.008]],'red',.002)
    ring('Thruster',(0,-.23,0),.058,.04,.04,'charcoal')
    return c
def build_fighter():
    c=start('Fighter');root=pivot('Tangerine')
    cham('Pelvis',(0,-.012,.899),(.654,.435,.31),'charcoal',.09,.012)
    cham('Abdominal guard',(0,.185,.905),(.49,.14,.253),'tangerine',.072)
    cyl('Waist bearing',(0,0,1.026),.273,.168,'black','Z',12)
    cyl('Waist trim',(0,0,1.014),.281,.036,'gold')
    for s in [-1,1]:
        side='R' if s==1 else 'L'
        dy=-.125*s
        hip=pivot('Hip_'+side,(s*.25,0,.916),root)
        rod('Thigh strut',(s*.249,0,.91),(s*.375,dy+.063,.589),.13,'steel',8)
        hull('Folded thigh',[(s*.37,dy+.02,.599,.276,.267,.055),(s*.281,.02,.847,.319,.323,.05)],'orange',.014)
        cyl('Hip hub',(s*.332,0,.888),.129,.105,'black','X')
        cyl('Hip hub inset',(s*.393,0,.888),.083,.025,'gold','X',8)
        knee=pivot('Knee_'+side,(s*.383,dy+.042,.56),hip)
        cyl('Hinge',(s*.379,dy+.047,.554),.147,.347,'charcoal','X')
        cyl('Hinge rim',(s*.556,dy+.047,.554),.102,.04,'amber','X',10)
        stud((s*.58,dy+.047,.554),.068,'X')
        hull('Kneepad',[(s*.4,dy+.196,.446,.245,.082,.026),(s*.377,dy+.222,.65,.256,.11,.025)],'ivory')
        hull('Armored shin',[(s*.477,dy-.064,.181,.31,.362,.052),(s*.383,dy+.024,.507,.351,.364,.066)],'orange',.013)
        hull('Calf undercut',[(s*.476,dy-.13,.211,.224,.293,.038),(s*.401,dy-.096,.421,.251,.263,.05)],'tangerine')
        for i in [-1,1]:
            rod('Hydraulic',(s*.406+i*.064,dy-.147,.55),(s*.484+i*.064,dy-.227,.263),.033,'nickel',8)
            rod('Sleeve',(s*.424+i*.064,dy-.178,.469),(s*.484+i*.064,dy-.227,.263),.048,'charcoal',8)
        ankle=pivot('Ankle_'+side,(s*.478,dy,.194),knee)
        cyl('Ankle',(s*.48,dy-.044,.17),.118,.393,'charcoal','X')
        stud((s*.686,dy-.044,.17),.069,'X')
        x=.485*s
        hull('Rubber sole',[(x,dy+.055,.005,.418,.657,.078),(x,dy+.055,.067,.438,.681,.073)],'black',.009)
        hull('Boot',[(x,dy+.054,.058,.435,.662,.068),(x,dy+.054,.169,.39,.592,.071)],'tangerine',.007)
        hull('Cap toe',[(x,dy+.218,.091,.407,.328,.058),(x,dy+.188,.195,.38,.302,.058)],'orange')
        hull('Instep',[(x,dy+.198,.186,.266,.259,.037),(x,dy+.13,.258,.203,.174,.039)],'ivory')
        cham('Heel tab',(x,dy-.254,.127),(.227,.067,.114),'ivory',.02)
    body=pivot('Torso',(0,0,1.04),root)
    hull('Reactor',[(0,0,1.027,.538,.412,.1),(0,0,1.368,1.024,.623,.114),(0,0,1.493,.836,.559,.1)],'charcoal',.017)
    hull('Cuirass',[(0,.175,1.048,.465,.263,.065),(0,.235,1.278,.869,.345,.08),(0,.201,1.418,.783,.319,.05)],'orange',.01)
    plate('Chest inlay',[(-.358,1.327),(-.208,1.338),(0,1.238),(.208,1.338),(.358,1.327),(0,1.148)],.41,.025,'ivory')
    cham('Collar',(0,.19,1.435),(.705,.418,.183),'tangerine',.073,.009)
    for s in (-1,1):
        hull('Pauldron support',[(s*.469,0,1.219,.172,.379,.061),(s*.535,0,1.446,.186,.437,.051)],'amber')
        cyl('Shoulder drive',(s*.555,0,1.372),.18,.176,'black','X')
        rod('Rear brace',(s*.422,-.201,1.367),(s*.276,-.286,1.106),.047,'gold',8)
    # This is the side the player sees in the shoulder view.
    cham('Backpack chassis',(0,-.319,1.299),(.677,.192,.484),'tangerine',.077,.012)
    cham('Heat shield',(0,-.412,1.298),(.564,.066,.402),'ivory',.06)
    cham('Vent recess',(0,-.452,1.302),(.481,.039,.299),'black',.039)
    for z in [1.215,1.304,1.393]:
        cham('Power cell',(0,-.478,z),(.353,.021,.027),'lit',.01,.002)
        cub('Louver',(0,-.488,z+.029),(.389,.072,.023),'steel',.003,(.38,0,0))
    for s in (-1,1):
        for z in (1.169,1.415):stud((s*.293,-.419,z),.021)
        cham('Coolant tank',(s*.373,-.254,1.297),(.092,.217,.367),'orange',.029)
    helmet=pivot('Head',(0,.045,1.495),body)
    hull('Helmet gasket',[(0,.09,1.453,.546,.481,.09),(0,.078,1.714,.609,.566,.108)],'black')
    hull('Helmet crown',[(0,.057,1.672,.712,.65,.1),(0,.009,1.802,.599,.529,.099),(0,-.02,1.841,.403,.391,.075)],'orange',.013)
    hull('Brow',[(0,.178,1.647,.72,.498,.057),(0,.138,1.717,.674,.437,.072)],'orange',.005)
    hull('Chin',[(0,.112,1.411,.5,.394,.078),(0,.114,1.499,.687,.569,.106)],'orange',.009)
    cham('Visor inset',(0,.352,1.571),(.602,.085,.165),'black',.046)
    plate('Ion visor',[(-.246,1.623),(.246,1.623),(.212,1.558),(.127,1.538),(.075,1.56),(-.075,1.56),(-.127,1.538),(-.212,1.558)],.4,.016,'lit')
    for s in [-1,1]:
        cham('Ear shell',(s*.321,.057,1.564),(.114,.507,.236),'tangerine',.047,.008)
        cyl('Receiver',(s*.385,.022,1.577),.078,.053,'charcoal','X',10)
        stud((s*.416,.022,1.577),.047,'X')
    cham('Rear helmet',(0,-.237,1.568),(.591,.113,.227),'orange',.061)
    cham('Rear optic',(0,-.299,1.601),(.342,.039,.077),'black',.026)
    cham('Rear light',(0,-.324,1.601),(.258,.018,.026),'lit',.011,.001)
    cub('Rescue stripe',(0,-.042,1.845),(.095,.277,.009),'ivory',.002)
    cyl('Aerial base',(.238,-.137,1.801),.053,.076,'amber')
    rod('Aerial',(.238,-.137,1.803),(.311,-.175,2.092),.033,'orange',7,.001,.009)
    for s in [-1,1]:
        shoulder=pivot('Shoulder_'+('R' if s>0 else 'L'),(s*.532,0,1.397),body)
        x=s*.646
        hull('Shoulder armor',[(x,-.012,1.238,.344,.444,.075),(x,0,1.496,.438,.547,.084),(s*.613,-.029,1.591,.309,.39,.074)],'orange',.012)
        cyl('Arm joint',(s*.842,0,1.385),.107,.055,'tangerine','X',8)
        stud((s*.878,0,1.385),.063,'X')
        for a in [-1,1]:
            plate('Folded rank stripe',[(x-.136,1.381),(x-.136,1.316),(x,1.249),(x+.136,1.316),(x+.136,1.381),(x,1.317)],a*.259-.009,.014,'ivory',.002)
        rod('Upper arm',(x,0,1.281),(s*.687,.138,1.08),.122,'steel',8)
        cyl('Elbow',(s*.687,.126,1.084),.146,.307,'black','X',10)
        stud((s*.848,.126,1.084),.063,'X')
        if s<0:
            cham('Offhand vambrace',(-.631,.275,1.043),(.347,.379,.305),'orange',.072)
            cham('Wrist cuff',(-.626,.451,1.046),(.329,.113,.279),'ivory',.036)
            cham('Glove',(-.603,.559,1.04),(.241,.184,.231),'charcoal',.033)
            for j in range(3):cham('Knuckle',(-.69+j*.083,.646,1.046),(.071,.067,.171),'steel',.016)
        else:
            gun=pivot('Gatling',(.689,.114,1.09),shoulder)
            x=.701;z=1.088
            for name,y,l,w,h,m in [('Breech',.174,.313,.421,.384,'tangerine'),('Handguard',.317,.297,.447,.404,'orange'),('Handguard stripe',.381,.143,.461,.417,'ivory'),('Collet',.529,.123,.348,.333,'charcoal')]:
                cham(name,(x,y,z),(w,l,h),m,.083,.007)
            for i in range(3):cub('Breech vents',(.928,.236+i*.043,1.099),(.012,.023,.115),'amber',.002,(-.19,0,0))
            cyl('Gun coupling',(x,.598,z),.188,.14,'steel','Y')
            rotor=pivot('Rotor',(x,.679,z),gun)
            cyl('Main shaft',(x,.985,z),.061,.698,'black','Y')
            for j in range(6):
                a=j*pi/3;dx=x+.128*cos(a);dz=z+.128*sin(a)
                cyl('Barrel',(dx,.991,dz),.049,.764,'nickel','Y',10)
                ring('Ferrule',(dx,1.389,dz),.051,.034,.066,'gold','Y',10)
                cyl('Bore',(dx,1.39,dz),.034,.054,'black','Y',10,0)
            for y,l,r,m in [(.702,.064,.201,'black'),(.853,.047,.197,'steel'),(.942,.142,.208,'ivory'),(1.045,.063,.2,'charcoal'),(1.345,.083,.193,'charcoal')]:
                cyl('Barrel clamp',(x,y,z),r,l,m,'Y',14,.007)
            pivot('Muzzle',(x,1.442,z),rotor)
    pod=pivot('Launcher',(-.638,-.098,1.56),body)
    cham('Pod support',(-.646,-.082,1.598),(.246,.351,.263),'steel',.04)
    x=-.674;z=1.82
    cham('Salvo housing',(x,-.087,z),(.69,.783,.479),'ivory',.086,.009)
    cham('Finishing band',(x,-.32,z),(.697,.085,.487),'orange',.086)
    cham('Rocket tray',(x,.314,z),(.631,.058,.424),'amber',.062)
    cham('Launcher face',(x,.345,z),(.596,.032,.394),'charcoal',.059)
    cham('Backblast shield',(x,-.477,z),(.617,.046,.409),'steel',.05)
    for j in range(2):
        for i in range(3):
            xx=x+(i-1)*.182;zz=z+(j-.5)*.181
            cyl('Silo',(xx,.369,zz),.087,.047,'black','Y',10)
            ring('Launch collar',(xx,.388,zz),.086,.068,.018,'gold','Y',10)
            lathe('Rocket nose',(xx,.374,zz),(xx,.548,zz),[(0,.07),(.48,.067),(.88,.026),(1,.008)],'red',10)
            cyl('Exhaust',(xx,-.509,zz),.077,.027,'black','Y',10)
            ring('Exhaust rim',(xx,-.525,zz),.079,.059,.026,'nickel','Y',10)
            ring('Nozzle',(xx,-.526,zz),.047,.033,.018,'amber','Y',10)
    for a in (-1,1):
        for i in range(3):cub('Pod chevron',(x+a*.347,.015+i*.08,z),(.01,.039,.208),'tangerine',.001,(.32,0,0))
    pivot('LaunchPoint',(x,.548,z),pod)
    return c
