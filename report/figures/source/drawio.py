from xml.sax.saxutils import escape, quoteattr
BLUE='#2F5496'; LB='#D9E2F3'; YEL='#FFF2CC'; YB='#BF9000'; GRN='#E2EFDA'; GB='#548235'; RED='#C00000'; GREY='#F2F2F2'
FONT='fontFamily=Arial;fontSize=12;'
class Page:
    def __init__(s,name,w=1200,h=900):
        s.name=name; s.cells=[]; s.n=0; s.w=w; s.h=h
    def _id(s): s.n+=1; return f'c{s.n}'
    def v(s,label,x,y,w,h,style):
        i=s._id(); s.cells.append(f'<mxCell id="{i}" value={quoteattr(label)} style={quoteattr(style)} vertex="1" parent="1"><mxGeometry x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" as="geometry"/></mxCell>'); return i
    def box(s,label,cx,cy,w=200,h=55,fill='#FFFFFF',stroke=BLUE,extra='rounded=1;',fs=12):
        return s.v(label,cx-w/2,cy-h/2,w,h,f'{extra}whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};fontFamily=Arial;fontSize={fs};')
    def e(s,src,tgt,label='',style='',pts=(),dashed=False,color=BLUE,arrow=True,orth=False):
        i=s._id()
        st=('edgeStyle=orthogonalEdgeStyle;' if orth else 'edgeStyle=none;')+f'rounded=0;html=1;strokeColor={color};strokeWidth=1.5;fontFamily=Arial;fontSize=11;labelBackgroundColor=#FFFFFF;'+('endArrow=block;endFill=1;' if arrow else 'endArrow=none;')+('dashed=1;' if dashed else '')+style
        p=''.join(f'<mxPoint x="{x:.0f}" y="{y:.0f}"/>' for x,y in pts)
        geo=f'<mxGeometry relative="1" as="geometry">{"<Array as=\"points\">"+p+"</Array>" if pts else ""}</mxGeometry>'
        s.cells.append(f'<mxCell id="{i}" value={quoteattr(label)} style={quoteattr(st)} edge="1" parent="1" source="{src}" target="{tgt}">{geo}</mxCell>'); return i
    def xml(s):
        return (f'<diagram name={quoteattr(s.name)} id="{abs(hash(s.name))%10**8}"><mxGraphModel dx="1200" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{s.w}" pageHeight="{s.h}" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'+''.join(s.cells)+'</root></mxGraphModel></diagram>')
def save(pages,fn):
    open(fn,'w').write('<mxfile host="app.diagrams.net" type="device">'+''.join(p.xml() for p in pages)+'</mxfile>')
