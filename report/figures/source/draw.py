import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Ellipse, Circle, Rectangle
plt.rcParams['font.family']='DejaVu Sans'
BLUE='#2F5496'
def box(ax,x,y,t,w=2.0,h=0.55,fc='white',ec=BLUE,fs=9,round_=True):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0,rounding_size=0.12' if round_ else 'square,pad=0',fc=fc,ec=ec,lw=1.2,zorder=3))
    ax.text(x,y,t,ha='center',va='center',fontsize=fs,zorder=4)
def diamond(ax,x,y,t,w=1.5,h=0.75,fs=9):
    ax.add_patch(Polygon([(x-w/2,y),(x,y+h/2),(x+w/2,y),(x,y-h/2)],fc='#FFF2CC',ec='#BF9000',lw=1.2,zorder=3))
    ax.text(x,y,t,ha='center',va='center',fontsize=fs,zorder=4)
def arrow(ax,pts,label=None,lpos=0,dx=0.08,dy=0.08,style='-',color=BLUE,fs=8,head=True):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    ax.plot(xs[:-1]+[xs[-1]],ys,color=color,lw=1.2,ls=style,zorder=2) if not head else ax.plot(xs[:-1],ys[:-1],color=color,lw=1.2,ls=style,zorder=2)
    if head:
        ax.annotate('',xy=pts[-1],xytext=pts[-2],arrowprops=dict(arrowstyle='-|>',color=color,lw=1.2,ls=style,mutation_scale=12,shrinkA=0,shrinkB=0),zorder=2)
    if label:
        p=pts[lpos]; ax.text(p[0]+dx,p[1]+dy,label,fontsize=fs,color='black',zorder=5,
                            bbox=dict(fc='white',ec='none',pad=0.5))
def stick(ax,x,y,label,color='black',s=0.35,fs=10):
    ax.add_patch(Circle((x,y+1.5*s),0.28*s,fc='white',ec=color,lw=1.4,zorder=3))
    ax.plot([x,x],[y+1.22*s,y+0.4*s],color=color,lw=1.4,zorder=3)
    ax.plot([x-0.5*s,x+0.5*s],[y+0.95*s,y+0.95*s],color=color,lw=1.4,zorder=3)
    ax.plot([x-0.4*s,x,x+0.4*s],[y-0.2*s,y+0.4*s,y-0.2*s],color=color,lw=1.4,zorder=3)
    ax.text(x,y-0.45*s,label,ha='center',va='top',fontsize=fs,weight='bold',color=color)
def oval(ax,x,y,t,w=2.2,h=0.75,fc='white',ec=BLUE,fs=8.5,tc='black'):
    ax.add_patch(Ellipse((x,y),w,h,fc=fc,ec=ec,lw=1.2,zorder=3))
    ax.text(x,y,t,ha='center',va='center',fontsize=fs,zorder=4,color=tc)
