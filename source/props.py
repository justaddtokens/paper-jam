def handle(x,y,z,s=1):
    for a in (-1,1):
        cyl('Handle pin',(x+a*.366*s,y,z),.075*s,.105*s,'gold','Y',12)
        stud((x+a*.366*s,y+.06*s,z),.038*s)
    wire('Bent brass pull',[(x+dx*s,y+dy*s,z) for dx,dy in [(-.35,.022),(-.291,.128),(-.21,.164),(.21,.164),(.291,.128),(.35,.022)]],.057*s,'nickel',8)
def binder(x,y,z,s=1):
    cham('Binder body',(x,y,z+.087*s),(.368*s,.236*s,.199*s),'charcoal',.016)
    for a in [-1,1]:
        u=y+a*.097*s
        cyl('Clip roll',(x,u,z+.192*s),.029*s,.388*s,'black','X',8,0)
        coords=[(-.153,0),(-.087,.012),(-.055,.208),(-.094,.29),(-.059,.339),(0,.351),(.059,.339),(.094,.29),(.055,.208),(.087,.012),(.153,0)]
        wire('Wire handle',[(x+b*s,u+a*c*s*.21,z+(.196+c)*s) for b,c in coords],.011*s,'nickel')
def books(x0,y,z,num,scale):
    x=x0
    for i in range(num):
        h=random.uniform(1.34,2.33)*scale
        d=random.uniform(1.04,1.42)*scale;w=random.uniform(.176,.378)*scale
        x+=.5*w
        m=random.choice(['ivory','coral','teal','lemon','ochre','sage','sand','navy','ice'])
        cub('Pages',(x,y,z+h/2),(w-.025,d,h-.05),'paper',.012)
        for a in [-1,1]:
            cub('Endpaper',(x+a*(w/2-.01),y,z+h/2),(.027,d+.05,h),m,.008)
        cub('Cloth spine',(x,y-d/2,z+h/2),(w,.093,h),m,.023)
        for f in [.122,.157,.83]:
            cub('Spine foil',(x,y-d/2-.048,z+h*f),(w*.91,.008,.019*scale),'gold',0)
        cub('Title label',(x,y-d/2-.048,z+h*.63),(w*.58,.013,.273*scale),'ivory',.004)
        x+=.5*w+.029
def leaf(at,tip,width,mat1='lime',mat2='leaf',face=(0,-1,0)):
    p=V(at);v=V(tip)-p;u=v.cross(V(face)).normalized()*width
    w=u.cross(v).normalized()*width*.33
    verts=[p,p+.225*v+u*.77,p+.526*v+u,p+v,p+.526*v-u,p+.225*v-u*.77,p+.43*v+w]
    o=mesh('Folded leaf',verts,[(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)],[mat1,mat2],indices=[0,0,0,1,1,1])
    solid=o.modifiers.new('Card weight','SOLIDIFY');solid.thickness=.012
def plant(x,y,z,s,vines=False):
    h=z+s*1.319
    lathe('Plant pot',(x,y,z),(x,y,h),[(0,.533*s),(.9,.716*s),(.9,.78*s),(1,.78*s),(1,.67*s),(.93,.655*s)],'sand',18,.016)
    cyl('Potting soil',(x,y,h-.063*s),.66*s,.047*s,'soil',N=18)
    for i in range(17):
        angle=i*2.4;u=V((cos(angle),sin(angle),0));v=V((0,0,1))
        p=V((x,y,h-.116*s))+u*.177*s
        t=p+u*random.uniform(.19,.81)*s+v*random.uniform(.25,.81)*s
        rod('Stem',p,t,.022*s,'stem',6,0)
        d=u*random.uniform(.312,1.01)+v*(.404+1.2*(i%3==1))
        leaf(t,t+d*s,random.uniform(.182,.437)*s,*random.choice([('lime','leaf'),('leaf','olive'),('olive','pine')]),face=(-.1,-1,.8))
    if vines:
        for i in range(4):
            p=V((x,y,h));pts=[p]
            for j in range(13-i):
                t=p+V((-.32-i*.331+.21*sin(j*.85+i),-1.17-.152*i,-.471*j+.39))*s
                pts.append(t)
                if j>0:
                    a=(-1)**(i+j)
                    leaf(t,t+V((a*.531,.092,-.842))*s,.281*s,*random.choice([('lime','leaf'),('leaf','olive')]))
            wire('Pothos',pts,.033*s,'stem')
def pencils(x,y,z):
    ring('Cup',(x,y,z+.657),.548,.491,1.314,'card','Z',18)
    for i,m in enumerate(['honey','coral','teal','lemon','navy','orange','olive','milk']):
        a=i*pi/4;v=V((cos(a),sin(a),0));p=V((x,y,z+.1))+v*.163
        t=p+v*random.uniform(.29,.516)+V((0,0,random.uniform(1.793,2.633)))
        u=(t-p).normalized()
        rod('Pencil',p,t,.086,m,6)
        rod('Sharpening',t,t+u*.264,.086,'kraft',6,.002,.013)
        rod('Graphite',t+u*.202,t+u*.28,.034,'black',6,0,.002)
def lamp(x,y,z):
    cyl('Lamp base',(x,y,z+.093),.846,.186,'sand',N=22,bev=.041)
    p=V((x,y,z+.15));q=V((x+.659,y,z+1.846));t=V((x-.747,y-.414,z+3.398))
    for b in [-1,1]:
        d=V((b*.103,0,0));rod('Lamp arm',p+d,q+d,.081,'oak',8);rod('Lamp arm',q+d,t+d,.081,'oak',8)
    for v in [p,q,t]:
        cyl('Joint',v,.187,.372,'walnut','Y')
        cyl('Pivot cap',v-V((0,.19,0)),.119,.036,'gold','Y')
    g=V((-.517,-.421,-.822)).normalized()
    lathe('Shade',t,t+g,[(0,.223),(.18,.361),(.851,.791),(.87,.817),(.94,.824),(.94,.772),(.2,.302)],'ivory',24,.008)
    rod('Lamp diffuser',t+.868*g,t+.923*g,.75,'bulb',24)
def storage(x,y,z,w,h,m):
    cub('Archive box',(x,y,z+h/2),(w,w*.732,h),m,.047)
    cub('Lid',(x,y,z+h-.061),(w+.086,w*.732+.11,.181),'sand',.03)
    cham('Label holder',(x,y-w*.366-.019,z+h*.524),(.871,.065,.394),'nickel',.031)
    cub('Linen insert',(x,y-w*.366-.061,z+h*.524),(.661,.01,.27),'ivory',.002)
    for a in [-1,1]:stud((x+a*.375,y-w*.366-.054,z+h*.524),.031)
def mug(x,y,z):
    lathe('Tea cup',(x,y,z),(x,y,z+1.398),[(0,.506),(.054,.587),(.966,.632),(1,.613),(1,.552),(.88,.536)],'ivory',28,.01)
    cyl('Tea',(x,y,z+1.29),.553,.023,'coffee',N=28)
    wire('Mug handle',[(x+.516+.551*sin(i*pi/12),y-.09,z+.685+.421*cos(i*pi/12)) for i in range(13)],.083,'milk',10)
    for a in [-1,1]:
        wire('Painted branch',[(x+dx,y+a*.622,z+dz) for dx,dz in [(-.13,.076),(-.111,.414),(0,.683),(.167,.911)]],.015,'olive')
        for dx,dz,k in [(-.1,.357,-1),(-.103,.429,1),(-.051,.612,-1),(.021,.717,1),(.104,.839,-1)]:
            leaf((x+dx,y+a*.631,z+dz),(x+dx+.218*k,y+a*.62,z+dz+.184),.078,'olive','leaf')
def monitor(x,y):
    cham('Foot',(x,y,.065),(2.883,1.431,.13),'charcoal',.041)
    cub('Monitor stand',(x,y+.13,.819),(.482,.26,1.42),'steel',.043)
    cham('Monitor casing',(x,y,2.677),(6.93,.365,4.009),'charcoal',.107,.032)
    cham('Bezel',(x,y-.182,2.701),(6.772,.056,3.724),'black',.064)
    cham('Screen',(x,y-.218,2.694),(6.675,.023,3.628),'lcd',.031)
    cub('Power LED',(x+3.115,y-.2,.775),(.129,.026,.024),'lit',0)
    points=[(0,1.021),(.932,.662),(.858,-.097),(.692,-.492),(.397,-.801),(0,-1.091),(-.397,-.801),(-.692,-.492),(-.858,-.097),(-.932,.662)]
    for i in range(10):
        a,b=points[i],points[(i+1)%10]
        plate('Shield outline',[(x+u*s,2.698+v*s) for (u,v),s in [(a,1),(b,1),(b,.854),(a,.854)]],y-.241,.012,'lit',.001)
    for j in range(5):
        cub('Data dash',(x-2.647,y-.242,3.973-.137*j),(.201+.076*j,.012,.027),'ice',0)
    for i in range(9):
        cub('Status tick',(x+2.15+i*.1,y-.24,1.14),(.063,.01,.043),'lit' if i<7 else 'marine',0)
    wire('HDMI',[(x,y+.28,1.17),(x+1.133,y+.42,.17),(x+2.499,y-.21,.047),(x+1.959,y-1.92,.048),(x+.412,y-2.26,.052)],.046,'charcoal')
def keyboard(x,y):
    cub('Keyboard tray',(x,y,.085),(5.76,1.926,.17),'charcoal',.058)
    for j in range(5):
        for i in range(16):
            if not j and 4<i<11:continue
            w=2.303 if not j and i==4 else .297
            m='orange' if i==0 and j==4 else 'teal' if i==15 and j==1 else 'milk' if 0<i<14 else 'sand'
            px=x+(i-7.5)*.336+(w-.297)/2;py=y+(j-2)*.354
            hull('Keycap',[(px,py,.164,w,.315,.028),(px,py+.012,.296,w-.042,.26,.019)],m,.008)
            if i%5 and j>0:cub('Mark',(px-.046,py+.041,.298),(.056,.021,.006),'steel',0)
