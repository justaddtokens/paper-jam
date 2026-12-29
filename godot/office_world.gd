extends RefCounted

# Coordinates on the LongOffice model in game units. Negative Z points at the door.
# Each stop stores the foot position, travel time from the preceding stop,
# jump apex above the line, and the type of motion.
const RUN=0
const JUMP=1
const CLIMB=2
const DESK=3
const FLOOR=-7.739
const ENTRANCE=Vector3(.0,-7.826,-50.9)
const DESK_FRONT=.07
const DESK_BACK=2.87
const LEFT=-2.558
const RIGHT=4.19

static func clamp_player(pos):
    return Vector3(clampf(pos.x,LEFT,RIGHT),.004,clampf(pos.z,DESK_FRONT,DESK_BACK))

static func route(lane,spread):
    var a=spread
    var side=signf(lane)
    var door=ENTRANCE+Vector3(clampf(lane*.79+a*.933,-4.16,2.68),0,0)
    var steps=[[door,0.,0.,RUN]]
    steps.append([Vector3(door.x*.84-.37,FLOOR,-45.37),.764,.0,RUN])
    steps.append([Vector3(clampf(door.x*.97-.205,-4.256,.528),FLOOR,-40.062),1.416,.0,RUN])
    steps.append([Vector3(lane*1.385+1.74*a,FLOOR,-34.5+a*.91),.833,0.,RUN])
    steps.append([Vector3(lane*1.792+1.137*a,FLOOR,-24.36),1.304,0.,RUN])
    if abs(lane)<2:
        # Three lanes fan in from the rug and jump the open drawers.
        var x=1.566+lane*1.10+.396*a
        steps.append([Vector3(x-.683+1.819*a,FLOOR,-17.516),1.121,0.,RUN])
        steps.append([Vector3(x,-2.51,-7.953),1.252,4.26,JUMP])
        steps.append([Vector3(x+.19,-2.51,-6.928),.275,0.,RUN])
        steps.append([Vector3(x-.21,-1.532,-4.962),.656,1.411,JUMP])
        steps.append([Vector3(x+.173,-1.532,-4.009),.252,0.,RUN])
        steps.append([Vector3(x+.014,-.56,-1.99),.629,1.259,JUMP])
        steps.append([Vector3(x-.251,.004,.109),.561,1.351,JUMP])
    else:
        var x=-6.95 if side<0 else 8.26
        var z=-13.05 if side<0 else -15.12
        var edge=-3.207 if side<0 else 5.327
        steps.append([Vector3(x+.71*a,-5.36,z-5.12),.868,2.04,JUMP])
        steps.append([Vector3(x+side*.11+.8*a,-2.338,z-.226),.921,3.44,JUMP])
        steps.append([Vector3(x-side*1.353,-2.29,z+.28),.321,0.,RUN])
        if abs(lane)==3:
            steps.append([Vector3(x-side*1.677,-2.052,z+3.084),.546,0.,CLIMB])
            steps.append([Vector3(edge+side*.424,-1.801,-5.353),1.031,0.,CLIMB])
            steps.append([Vector3(edge+side*.156,-.735,-2.639),.727,0.,CLIMB])
            steps.append([Vector3(edge,.032,-.768),.5,0.,CLIMB])
            steps.append([Vector3(edge-side*.894,.004,.154),.394,.56,JUMP])
        else:
            # The leap from the seat comes in above the main drawer attack.
            steps.append([Vector3(x-side*1.817,-2.337,z+2.036),.42,0.,RUN])
            steps.append([Vector3(edge-side*1.16+.45*a,.004,.298),1.631,4.51,JUMP])
    var finish=steps[-1][0]
    steps.append([Vector3(finish.x*.61,.004,2.345),1.427,0.,DESK])
    var time=0.
    for s in steps:
        time+=s[1]
        s[1]=time
    return steps

static func pose(e):
    var steps=e.path
    while e.step<steps.size()-1 and e.time>=steps[e.step][1]:e.step+=1
    var b=steps[e.step]
    var a=steps[e.step-1]
    var t=clampf((e.time-a[1])/(b[1]-a[1]),0,1)
    var p=a[0].lerp(b[0],t)
    var beat=e.time*17.1+e.phase
    var bug=e.obj
    var on_wire=b[3]==CLIMB
    var airborne=b[3]==JUMP
    if airborne:
        p.y+=4*t*(1-t)*b[2]
    elif on_wire:
        p.y+=sin(beat)*.045
    else:
        p.y+=absf(sin(beat))*.076
    bug.position=p
    # Keep the cutout facing the desk at every point on a route. Local
    # motion differentiates the three behaviors without hiding any rays.
    var core=e.core
    core.look_at(e.camera.global_position)
    core.rotate_object_local(Vector3.UP,.095*sin(beat*.34))
    var roll=sin(beat*.5)*.081
    if on_wire:roll=.166*sin(beat*.42)
    if airborne:roll=.286*sin(TAU*t)
    core.rotate_object_local(Vector3.BACK,roll)
    return e.time>=steps[-1][1]
