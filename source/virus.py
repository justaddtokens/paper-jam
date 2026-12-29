"""Extruded paper silhouette traced from the supplied 860-square WebP.
The 50% edge contour is simplified to a two-pixel tolerance in source coordinates.
Keeping the contour here makes rebuilding the GLBs independent of the Downloads file.
"""
STAR_POINTS = [
    (238,0), (274,4), (291,18), (348,148), (421,288), (433,328), (438,328),
    (439,322), (462,65), (476,30), (495,17), (505,13), (524,22), (541,47),
    (529,129), (496,303), (503,303), (510,297), (604,175), (656,118), (681,97),
    (719,96), (747,136), (734,180), (620,327), (591,378), (593,381), (607,380),
    (700,359), (826,338), (854,351), (857,368), (846,394), (778,412), (688,429),
    (582,454), (568,460), (628,467), (720,468), (813,475), (842,493), (860,516),
    (860,520), (856,536), (813,557), (572,498), (564,499), (564,503), (606,544),
    (668,598), (766,691), (768,713), (758,726), (745,724), (666,665), (572,583),
    (563,580), (563,587), (568,595), (663,735), (667,775), (660,788), (642,794),
    (613,788), (552,701), (473,574), (469,577), (445,838), (434,850), (409,860),
    (386,844), (375,820), (375,812), (411,644), (427,548), (418,553), (292,726),
    (238,784), (231,791), (218,796), (191,784), (192,761), (205,740), (342,564),
    (376,526), (377,517), (149,665), (107,670), (90,654), (92,627), (103,616),
    (169,571), (332,481), (340,472), (338,464), (38,452), (19,448), (0,423),
    (2,409), (19,398), (341,422), (342,416), (333,408), (160,294), (84,240),
    (71,223), (66,186), (81,169), (89,161), (129,165), (329,318), (337,316),
    (334,306), (284,216), (207,87), (198,41), (222,8),
]
STAR_DIAMETER=1.12
mat('Starburst','DB7857',grain=False)
mat('Cut edge','843820',grain=False)

def build_virus(pose):
    c=start(pose)
    root=pivot(pose+'Rig')
    radius=STAR_DIAMETER/2
    pivot(pose+'Core',(0,0,radius),root)
    # +Y is the front of the character. The camera sees its local -X on the right.
    rim=[(radius-x/860*STAR_DIAMETER, STAR_DIAMETER*(1-y/860)) for x,y in STAR_POINTS]
    depth={'Crawler':.085, 'Climber':.068, 'Jumper':.076}[pose]
    # A narrow rolled edge keeps the spokes visible against the sunlit hallway.
    # Place it inside the traced outline, including at the tips of the short rays.
    inset=[]
    for i,pt in enumerate(rim):
        here=V(pt)
        left=here-V(rim[i-1])
        right=V(rim[(i+1)%len(rim)])-here
        def normal(v):
            return V((-v.y,v.x)).normalized()
        a,b=normal(left),normal(right)
        w=min(.0095,.32*left.length,.32*right.length)
        inset.append(here+(a+b)*w/max(.59,1+a.dot(b)))
    verts=[(x,y,z) for pts,y in [(inset,-depth/2),(rim,-depth/2+.009),
                                (rim,depth/2-.009),(inset,depth/2)] for x,z in pts]
    n=len(rim)
    faces=[tuple(range(n)),tuple(reversed(range(3*n,4*n)))]
    for ring_id in range(3):
        for i in range(n):
            a=ring_id*n+i
            b=ring_id*n+(i+1)%n
            faces.append((a,b,n+b,n+a))
    mesh(pose+' • die-cut star',verts,faces,['Starburst','Cut edge'],indices=[0,0]+[1]*(3*n))
    return c
