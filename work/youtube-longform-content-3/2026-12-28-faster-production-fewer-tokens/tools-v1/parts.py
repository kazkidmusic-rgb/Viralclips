"""marks in scene code, so that scene_check.py can measure an object. In a normal render a mark does nothing.
    with part(c,'bench') as c: ...draw the bench with c...
Numbered marks ('visitor:0', 'visitor:1') belong to one group, 'visitor'."""
import skia,contextlib
MODE=None                                   # None, or a dict(kind='full'|'show', ...), set by scene_check.py only
@contextlib.contextmanager
def part(c,name):
    M=MODE
    if M is None:yield c;return
    g=name.split(':')[0]
    if M['kind']=='full' or g in M.get('hide',()):      # on a canvas of its own: the whole object, whatever covers or clips it
        s=skia.Surface(M['w'],M['h']);k=s.getCanvas();k.setMatrix(c.getTotalMatrix());yield k
        if M['kind']=='full':M['out'].setdefault(name,[]).append(s.makeImageSnapshot().toarray()[...,3]>127)
    elif g==M.get('paint'):                             # one flat colour, so that the visible pixels can be found
        c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(M['colour'],skia.BlendMode.kSrcIn)));yield c;c.restore()
    else:yield c
def spot(c,name,p,r=9):
    """a point to measure from, such as the place in the hand where a tool must be; it is never drawn in the picture"""
    if MODE and MODE['kind']=='full':
        with part(c,name) as k:k.drawCircle(float(p[0]),float(p[1]),r,skia.Paint(AntiAlias=True))
