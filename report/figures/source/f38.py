from draw import *
import math
fig,ax=plt.subplots(figsize=(9.5,9.2)); ax.set_xlim(-0.3,14.2); ax.set_ylim(-0.6,11.3); ax.axis('off')
ax.add_patch(Rectangle((1.3,-0.3),11.0,11.1,fc='none',ec='black',lw=1.2))
ax.text(1.45,10.6,'Deepfake Detection Web Application',fontsize=10,weight='bold',va='center')
s=1.22; Y=lambda i:9.6-i*s
UC=[('Register',9.9-0*1.3+0.1),('Log in',9.4-0.5),('View results',7.5),('View history',6.2),('Manage users',4.9),('Upload video',3.0)]
UC=[('Register',9.8),('Log in',8.6),('View results',7.3),('View history',6.0),('Manage users',4.7),('Upload video',2.6)]
ucp={}
for t,y in UC: oval(ax,3.1,y,t,w=2.0,h=0.7,fs=9); ucp[t]=(3.1,y)
MC=['Guess or reuse\na password','Hijack a\nsession',"View others' results\nor open admin panel",'Upload a malicious\nfile as a video','Flood the service\nwith uploads','Inject input or trigger\nrevealing errors','Obtain stored\nvideos','Deny an action\nafter doing it']
FT=['Authentication','Session\nmanagement','Authorisation','Secure file\nupload','Resource\nprotection','Input validation and\nerror handling','Data protection','Security logging']
TH=[['Log in'],['View results'],['View history','Manage users'],['Upload video'],['Upload video'],[],['Upload video'],['Upload video','Manage users']]
MX,FX=7.0,10.75
for i,(m,f,th) in enumerate(zip(MC,FT,TH)):
    y=Y(i)
    oval(ax,MX,y,m,w=2.95,h=0.85,fc='#404040',ec='black',tc='white',fs=8.2)
    oval(ax,FX,y+0.27,f,w=2.75,h=0.64,fs=8.0)
    # mitigates
    arrow(ax,[(FX-1.375,y+0.27),(MX+1.42,y+0.12)],color='#548235')
    for u in th:
        ux,uy=ucp[u]
        arrow(ax,[(MX-1.47,y),(ux+1.0,uy)],color='#C00000',style='--')
ax.text(MX,Y(5)-0.6,'«threatens» all use cases',fontsize=7.5,color='#C00000',ha='center')
# attacker bus
AX=13.3; ystart=Y(0)-0.3; yend=Y(7)-0.3
stick(ax,AX,4.6,'Attacker',color='#C00000',s=0.45)
ax.plot([12.6,12.6],[ystart,yend],color='black',lw=1.0)
ax.plot([12.6,AX-0.3],[4.6+0.4,4.6+0.4],color='black',lw=1.0)
for i in range(8):
    y=Y(i)-0.3; xe=MX+1.475*math.sqrt(max(0,1-(0.3/0.425)**2))
    ax.plot([12.6,xe],[y,y],color='black',lw=1.0,zorder=1)
# legit actors
stick(ax,0.45,7.9,'User',s=0.45); stick(ax,0.45,3.3,'Administrator',s=0.45)
for u in ['Register','Log in','View results','View history','Upload video']:
    ux,uy=ucp[u]; ax.plot([0.75,ux-1.0],[7.9+0.4,uy],color='black',lw=1.0,zorder=1)
for u in ['Log in','Manage users']:
    ux,uy=ucp[u]; ax.plot([0.75,ux-1.0],[3.3+0.4,uy],color='black',lw=1.0,zorder=1)
# legend
lx=1.5; ly=-0.05
ax.plot([lx,lx+0.6],[ly,ly],color='#C00000',ls='--',lw=1.2); ax.text(lx+0.7,ly,'«threatens»',fontsize=8,va='center')
ax.plot([lx+2.2,lx+2.8],[ly,ly],color='#548235',lw=1.2); ax.text(lx+2.9,ly,'«mitigates»',fontsize=8,va='center')
ax.add_patch(Ellipse((lx+4.6,ly),0.5,0.25,fc='#404040',ec='black')); ax.text(lx+4.95,ly,'misuse case',fontsize=8,va='center')
ax.add_patch(Ellipse((lx+6.6,ly),0.5,0.25,fc='white',ec=BLUE)); ax.text(lx+6.95,ly,'use case / security feature',fontsize=8,va='center')
fig.savefig('fig3_8.png',dpi=300,bbox_inches='tight'); print('ok')
