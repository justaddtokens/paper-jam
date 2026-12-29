extends Control
var game
var font := SystemFont.new()
var ink := Color("1f242b")
var paper := Color("fff0c9")
var glow := Color("33f6eb")

func _ready():
    mouse_filter = MOUSE_FILTER_IGNORE
    font.font_names = PackedStringArray(["Bahnschrift","Segoe UI","Arial"])
    font.font_weight = 800
    set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)

func shape(points,col):
    draw_colored_polygon(PackedVector2Array(points),col)

func ticket(center:Vector2,w:float,h:float,col:Color,border:float=3.0):
    var corners = [Vector2(-w/2+10,-h/2),Vector2(w/2-10,-h/2),Vector2(w/2,-h/2+10),Vector2(w/2,h/2-10),Vector2(w/2-10,h/2),Vector2(-w/2+10,h/2),Vector2(-w/2,h/2-10),Vector2(-w/2,-h/2+10)]
    for i in range(8):corners[i]+=center
    shape(corners,col)
    if border>0:
        corners.append(corners[0])
        draw_polyline(PackedVector2Array(corners),paper,border,true)

func label(s,p,sz,col):
    var ext = font.get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,sz)
    draw_string(font,p+Vector2(-ext.x*0.5,font.get_ascent(sz)-ext.y*0.5),s,HORIZONTAL_ALIGNMENT_LEFT,-1,sz,col)


func _draw():
    if game==null:return
    var mid=size*.5
    if game.mode=="preview":
        ticket(Vector2(193,66),328,76,ink,3)
        label("PAPER JAM",Vector2(193,66),47,paper)
        ticket(Vector2(141,121),198,34,Color("ffa638"),0)
        label("OFFICE FIGHT",Vector2(141,121),19,ink)
        ticket(Vector2(size.x-230,size.y-74),393,86,ink,3)
        label("CLICK TO DEFEND",Vector2(size.x-230,size.y-88),29,glow)
        label("Hold the desk through three waves",Vector2(size.x-230,size.y-55),17,paper)
        return
    ticket(Vector2(178,45),293,45,ink)
    for i in range(8):
        var x=74+i*29.25
        shape([Vector2(x,57),Vector2(x+9,33),Vector2(x+34,33),Vector2(x+25,57)],glow if game.hp>i else Color("43505a"))
    var shield=[Vector2(49,14),Vector2(79,24),Vector2(75,54),Vector2(66,67),Vector2(49,79),Vector2(32,67),Vector2(23,54),Vector2(19,24)]
    shape(shield,ink)
    shield.append(shield[0])
    draw_polyline(shield,paper,4,true)
    for i in range(shield.size()):shield[i]=Vector2(49,44)+(shield[i]-Vector2(49,44))*.65
    draw_polyline(shield,glow,6,true)
    ticket(Vector2(136,93),183,32,paper,0)
    label("WAVE   %02d / 03"%game.wave,Vector2(136,93),19,ink)
    ticket(Vector2(size.x-128,45),194,49,ink)
    for i in range(3):
        var c=Vector2(size.x-186+i*58,45)
        var full=game.rockets>i
        draw_set_transform(c,.65)
        shape([Vector2(-7,12),Vector2(-7,-11),Vector2(7,-11),Vector2(7,12)],paper if full else Color("50535b"))
        for s in [-1,1]:shape([Vector2(s*5,6),Vector2(s*12,15),Vector2(s*5,15)],Color("ff5236") if full else ink)
        shape([Vector2(-7,-11),Vector2(0,-22),Vector2(7,-11)],Color("ff5236") if full else ink)
    draw_set_transform(Vector2.ZERO)
    ticket(Vector2(size.x-135,92),170,32,paper,0)
    label("%03d  STOPPED"%game.score,Vector2(size.x-135,92),17,ink)
    if game.mode!="fight":
        var title={"won":"DESK SECURED","lost":"DESK BREACHED","paused":"PAUSED"}[game.mode]
        ticket(mid,553,133,ink)
        label(title,mid-Vector2(0,21),39,glow if game.mode!="lost" else Color("ff7396"))
        var action="Click to resume" if game.mode=="paused" else "Click to play again"
        var shortcuts="      /      M   Menu" if OS.has_feature("web") else "      /      M   Menu      /      Esc   Quit"
        label(action+shortcuts,mid+Vector2(0,28),19,paper)
        return
    if game.tutorial>0:
        ticket(Vector2(mid.x+140,size.y-38),790,41,ink,2)
        label("WASD   Move on desk       HOLD LMB   Gatling       RMB   Missile       ESC   Pause",Vector2(mid.x+140,size.y-38),18,paper)
    if game.last_wave>0:
        ticket(mid+Vector2(0,119),277,43,ink)
        label("WAVE  %02d    INCOMING"%game.wave,mid+Vector2(0,119),20,paper)
    if game.hurt>0:draw_rect(Rect2(Vector2.ZERO,size),Color(1,.04,.12,game.hurt*1.41),false,26)
    var aim_color=glow if game.hit>0 else Color.WHITE
    for i in range(4):
        var dir=Vector2.RIGHT.rotated(i*PI/2)
        var a=game.cursor+dir*7
        var b=game.cursor+dir*16
        draw_line(a,b,ink,5,true)
        draw_line(a,b,aim_color,2,true)
    draw_circle(game.cursor,3,ink)
    draw_circle(game.cursor,1.7,aim_color)
