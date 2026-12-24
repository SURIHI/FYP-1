from drawio import *
P=[]
# ---------- Figure 3.1
p=Page('Figure 3.1 Phases',1120,320); P.append(p)
labs=['<b>Phase 1</b><br>Problem Identification<br>and Planning<br><br><i>DSR 1–2: problem<br>and objectives</i>','<b>Phase 2</b><br>Requirements<br>and Design<br><br><i>DSR 3: design</i>','<b>Phase 3</b><br>Iterative Development<br>Versions 1–3<br><br><i>DSR 3–4: development<br>and demonstration</i>','<b>Phase 4</b><br>Evaluation<br><br><i>DSR 5: evaluation</i>','<b>Phase 5</b><br>Documentation and<br>Communication<br><br><i>DSR 6: communication</i>']
ids=[]
for k,l in enumerate(labs):
    ids.append(p.box(l,110+k*220,150,180,120,fill=YEL if k==2 else LB,stroke=YB if k==2 else BLUE))
for a,b in zip(ids,ids[1:]): p.e(a,b)
p.e(ids[2],ids[2],'build → test → refine',style='exitX=0.25;exitY=0;entryX=0.75;entryY=0;',pts=[(505,50),(595,50)],color=YB,orth=True)
p.e(ids[3],ids[2],'feedback',style='exitX=0.5;exitY=1;entryX=0.5;entryY=1;',pts=[(770,260),(550,260)],dashed=True,orth=True)
# ---------- Figure 3.2 Gantt
p=Page('Figure 3.2 Gantt chart',1200,620); P.append(p)
T=[('Phase 1: Proposal and supervisor meetings',1,1,3),('Phase 1: Literature review and research gap',1,4,9),('Phase 1: Proposal defence',1,6,7),
('Phase 2: Requirements (functional and security)',2,8,10),('Phase 2: Dataset access and environment setup',2,8,10),('Phase 2: System design, threat model and misuse cases',2,9,11),
('Phase 3: Version 1 prototype (FYP1)',3,10,13),('Phase 3: Version 2 (FYP2)',3,15,19),('Phase 3: Version 3 (FYP2)',3,19,23),
('Phase 4: Model evaluation',4,22,25),('Phase 4: Security testing',4,23,25),('Phase 4: User acceptance testing',4,25,26),
('Phase 5: FYP1 report and presentation',5,12,14),('Phase 5: FYP2 report, presentation and demonstration',5,26,28)]
C={1:BLUE,2:'#5B9BD5',3:YB,4:GB,5:'#7F7F7F'}
LX,CW,TOP,RH=340,28,70,34
p.v('<b>Task</b>',10,10,LX-10,TOP-10,'rounded=0;whiteSpace=wrap;html=1;fillColor=#D9E2F3;strokeColor=#000000;fontFamily=Arial;fontSize=12;')
p.v('<b>FYP1 (weeks 1–14)</b>',LX,10,14*CW,30,'rounded=0;html=1;fillColor=#D9E2F3;strokeColor=#000000;fontFamily=Arial;fontSize=12;')
p.v('<b>FYP2 (weeks 1–14)</b>',LX+14*CW,10,14*CW,30,'rounded=0;html=1;fillColor=#D9E2F3;strokeColor=#000000;fontFamily=Arial;fontSize=12;')
for w in range(28):
    p.v(str(w%14+1),LX+w*CW,40,CW,30,'rounded=0;html=1;fillColor=#FFFFFF;strokeColor=#000000;fontFamily=Arial;fontSize=10;')
    p.v('',LX+w*CW,TOP,CW,RH*len(T),'rounded=0;html=1;fillColor=none;strokeColor=#D9D9D9;')
for i,(t,ph,a,b) in enumerate(T):
    y=TOP+i*RH
    p.v(t,10,y,LX-10,RH,'rounded=0;whiteSpace=wrap;html=1;align=left;spacingLeft=6;fillColor=#FFFFFF;strokeColor=#000000;fontFamily=Arial;fontSize=11;')
    p.v('',LX+(a-1)*CW+1,y+7,(b-a+1)*CW-2,RH-14,f'rounded=0;html=1;fillColor={C[ph]};strokeColor=#000000;')
p.v('',LX+14*CW-1,10,2,TOP-10+RH*len(T),'rounded=0;html=1;fillColor=#000000;strokeColor=none;')
# ---------- Figure 3.3 WBS
p=Page('Figure 3.3 WBS',1000,520); P.append(p)
root=p.box('<b>Deepfake Detection Web Application</b>',490,40,380,50,fill=BLUE,stroke=BLUE,extra='rounded=0;fontColor=#FFFFFF;',fs=14)
br=['1. Project<br>management','2. Research','3. Detection<br>model','4. Web<br>application','5. Security']
leaf=[['1.1 Proposal','1.2 Gantt chart','1.3 Supervisor meetings','1.4 Reports and presentations'],['2.1 Literature review','2.2 Dataset access','2.3 Research gap'],
['3.1 Data preparation','3.2 Frame sampling','3.3 Face detection and cropping','3.4 Model training','3.5 Model evaluation'],
['4.1 Front-end','4.2 FastAPI back-end','4.3 Database','4.4 Authentication','4.5 Upload module','4.6 Result dashboard','4.7 Admin panel'],
['5.1 Security requirements','5.2 Threat model and misuse cases','5.3 Security controls','5.4 Security testing']]
for k in range(5):
    cx=90+k*200
    b=p.box(br[k],cx,150,160,55,fill=LB,extra='rounded=0;')
    p.e(root,b,style='exitX=0.5;exitY=1;entryX=0.5;entryY=0;',arrow=False,orth=True)
    h=len(leaf[k])*15+30
    l=p.v('<br>'.join(leaf[k]),cx-85,230,170,h,'rounded=0;whiteSpace=wrap;html=1;align=left;verticalAlign=top;spacingLeft=6;spacingTop=4;fillColor=#FFFFFF;strokeColor=#2F5496;fontFamily=Arial;fontSize=11;')
    p.e(b,l,style='exitX=0.5;exitY=1;entryX=0.5;entryY=0;',arrow=False)
# ---------- Figure 3.4 Architecture
p=Page('Figure 3.4 Architecture',960,720); P.append(p)
p.v('Presentation layer',40,10,640,90,f'rounded=1;arcSize=8;whiteSpace=wrap;html=1;fillColor={GREY};strokeColor=#7F7F7F;verticalAlign=top;fontFamily=Arial;fontSize=12;')
user=p.box('User / Administrator — web browser (HTML, CSS, JavaScript)',360,65,560,40)
p.v('Server (trust boundary)',10,140,930,570,f'rounded=0;whiteSpace=wrap;html=1;fillColor=none;strokeColor={RED};dashed=1;strokeWidth=2;verticalAlign=top;align=right;spacingRight=8;fontColor={RED};fontFamily=Arial;fontSize=12;')
app=p.v('Application layer: FastAPI back-end',40,175,880,125,f'rounded=1;arcSize=8;whiteSpace=wrap;html=1;fillColor={LB};strokeColor={BLUE};verticalAlign=top;fontFamily=Arial;fontSize=12;')
for k,t in enumerate(['Authentication and<br>session management','Role-based<br>access control','Upload<br>validation','Rate<br>limiter','Security<br>logging']):
    p.box(t,125+k*172,250,155,55)
pipe=p.v('Detection pipeline',40,340,880,125,f'rounded=1;arcSize=8;whiteSpace=wrap;html=1;fillColor={YEL};strokeColor={YB};verticalAlign=top;fontFamily=Arial;fontSize=12;')
st=[p.box(t,150+k*220,415,170,55) for k,t in enumerate(['Frame sampling<br>(OpenCV)','Face detection and<br>cropping (MTCNN)','EfficientNet<br>classifier','Score<br>aggregation'])]
for a,b in zip(st,st[1:]): p.e(a,b)
p.v('Data layer',200,505,560,180,f'rounded=1;arcSize=8;whiteSpace=wrap;html=1;fillColor={GRN};strokeColor={GB};verticalAlign=top;fontFamily=Arial;fontSize=12;')
tmp=p.v('Temporary video storage<br>(outside web root,<br>deleted after processing)',240,545,210,110,f'shape=cylinder3;boundedLbl=1;size=12;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor={BLUE};fontFamily=Arial;fontSize=12;')
db=p.v('SQLite database<br>(users, results, logs)',510,550,210,100,f'shape=cylinder3;boundedLbl=1;size=12;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor={BLUE};fontFamily=Arial;fontSize=12;')
p.e(user,app,'requests (HTTPS)',style='exitX=0.4;exitY=1;entryX=0.37;entryY=0;')
p.e(app,user,'result page (HTTPS)',style='exitX=0.5;exitY=0;entryX=0.6;entryY=1;',dashed=True)
p.e(app,pipe,'accepted video',style='exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
p.e(st[3],db,'result',style='exitX=0.5;exitY=1;entryX=0.7;entryY=0;')
p.e(tmp,st[0],'read video',style='exitX=0.2;exitY=0;entryX=0.5;entryY=1;',dashed=True)
p.e(app,tmp,'store video',style='exitX=0;exitY=0.8;entryX=0;entryY=0.5;',pts=[(25,275),(25,600)],dashed=True,orth=True)
p.e(app,db,'log events',style='exitX=1;exitY=0.8;entryX=1;entryY=0.5;',pts=[(930,275),(930,600)],dashed=True,orth=True)
# ---------- Figure 3.5 Flowchart
p=Page('Figure 3.5 Flowchart',920,1360); P.append(p)
TERM=f'ellipse;whiteSpace=wrap;html=1;fillColor={BLUE};strokeColor={BLUE};fontColor=#FFFFFF;fontFamily=Arial;fontSize=12;'
DIA=f'rhombus;whiteSpace=wrap;html=1;fillColor={YEL};strokeColor={YB};fontFamily=Arial;fontSize=12;'
PAR=f'shape=parallelogram;perimeter=parallelogramPerimeter;fixedSize=1;size=25;whiteSpace=wrap;html=1;fillColor={LB};strokeColor={BLUE};fontFamily=Arial;fontSize=12;'
X=260
s=p.v('Start',X-60,20,120,50,TERM); end=p.v('End',X-60,1270,120,50,TERM)
login=p.box('User logs in',X,125,220,50,fill=LB)
up=p.v('User uploads video',X-110,180,220,50,PAR)
val=p.v('File type, content,<br>size and duration valid?',X-120,260,240,110,DIA)
rej=p.box('Reject file and<br>show error message',800,315,200,60,fill=LB)
smp=p.box('Sample 8, 16 or 32 frames<br>(uniform or random)',X,428,220,55,fill=LB)
fd=p.box('Detect and crop faces<br>(MTCNN)',X,513,220,55,fill=LB)
ff=p.v('Face found?',X-100,570,200,90,DIA)
nf=p.box('Inform user that no face<br>was found; delete video',570,615,210,60,fill=LB)
cl=p.box('Classify each face<br>(EfficientNet)',X,718,220,55,fill=LB)
ag=p.box('Average frame scores into<br>a video-level score',X,803,220,55,fill=LB)
th=p.v('Score ≥ threshold<br>(0.5)?',X-100,860,200,100,DIA)
fk=p.box('Label video FAKE',140,1025,160,50,fill=LB); rl=p.box('Label video REAL',380,1025,160,50,fill=LB)
sv=p.box('Save result; delete video',X,1115,220,50,fill=LB)
sh=p.v('Display verdict, confidence,<br>frame scores and processing time',X-140,1175,280,60,PAR)
for a,b in [(s,login),(login,up),(up,val),(smp,fd),(fd,ff),(cl,ag),(ag,th),(sv,sh),(sh,end)]: p.e(a,b)
p.e(val,smp,'Yes'); p.e(val,rej,'No'); p.e(ff,cl,'Yes'); p.e(ff,nf,'No')
p.e(th,fk,'Yes',style='exitX=0;exitY=0.5;entryX=0.5;entryY=0;',pts=[(140,910)],orth=True); p.e(th,rl,'No',style='exitX=1;exitY=0.5;entryX=0.5;entryY=0;',pts=[(380,910)],orth=True)
p.e(fk,sv,style='exitX=0.5;exitY=1;entryX=0.25;entryY=0;',orth=True); p.e(rl,sv,style='exitX=0.5;exitY=1;entryX=0.75;entryY=0;',orth=True)
p.e(rej,end,style='exitX=0.5;exitY=1;entryX=1;entryY=0.7;',pts=[(800,1305)],orth=True)
p.e(nf,end,style='exitX=0.5;exitY=1;entryX=1;entryY=0.3;',pts=[(570,1285)],orth=True)
# ---------- Figure 3.6 Activity
p=Page('Figure 3.6 Activity diagram',920,1140); P.append(p)
for k,(t,fc,sc) in enumerate([('User',GREY,'#7F7F7F'),('Web Application',LB,BLUE),('Detection Model',YEL,YB)]):
    p.v(t,10+k*300,10,300,1110,f'swimlane;startSize=40;html=1;fillColor=#FFFFFF;swimlaneFillColor={fc};strokeColor={sc};fontStyle=1;fontFamily=Arial;fontSize=14;')
R=lambda r:110+105*r
U,Wc,M=160,460,760
st0=p.v('',U-13,R(0)-13,26,26,'ellipse;html=1;fillColor=#000000;strokeColor=#000000;')
reg=p.box('Register or log in',U,R(1),170,55); au=p.box('Authenticate user<br>and create session',Wc,R(1),200,55)
upl=p.box('Upload video',U,R(2),170,55); rl_=p.box('Apply rate limit and<br>validate the upload',Wc,R(2),200,55)
vd=p.v('Upload valid?',Wc-75,R(3)-38,150,76,DIA)
er=p.box('View error<br>message',95,R(3),130,55)
sto=p.box('Store file temporarily<br>and log the upload',Wc,R(4),200,55)
sm=p.box('Sample frames',M,R(4),200,55); dt=p.box('Detect and crop<br>faces (MTCNN)',M,R(5),200,55)
fo=p.v('Face found?',M-75,R(6)-38,150,76,DIA.replace(YEL,'#FFFFFF'))
cf=p.box('Classify faces and<br>aggregate scores',M,R(7),200,55)
sav=p.box('Save result, delete<br>video and log event',Wc,R(8),200,55)
vr=p.box('View result',215,R(8),140,55)
en=p.v('',U-15,R(9.2)-15,30,30,'ellipse;html=1;shape=endState;fillColor=#000000;strokeColor=#000000;')
p.e(st0,reg); p.e(reg,au); p.e(au,upl,style='exitX=0.5;exitY=1;entryX=0.5;entryY=0;',pts=[(Wc,R(1)+52),(U,R(1)+52)],orth=True)
p.e(upl,rl_); p.e(rl_,vd); p.e(vd,er,'No: reject and log'); p.e(vd,sto,'Yes'); p.e(sto,sm); p.e(sm,dt); p.e(dt,fo); p.e(fo,cf,'Yes')
p.e(fo,sav,'No: "no face found"',style='exitX=0;exitY=0.5;entryX=0.5;entryY=0;',pts=[(Wc,R(6))],orth=True)
p.e(cf,sav,'score',style='exitX=0.5;exitY=1;entryX=1;entryY=0.5;',pts=[(M,R(8))],orth=True)
p.e(sav,vr); p.e(vr,en,style='exitX=0.5;exitY=1;entryX=1;entryY=0.5;',pts=[(215,R(9.2))],orth=True)
p.e(er,en,style='exitX=0.5;exitY=1;entryX=0;entryY=0.5;',pts=[(95,R(9.2))],orth=True)
# ---------- Figure 3.7 DFD
p=Page('Figure 3.7 Data-flow diagram',1060,700); P.append(p)
q=lambda x,y:(x*100,(7-y)*100)
def circ(t,x,y,r=62):
    cx,cy=q(x,y); return p.v(t,cx-r,cy-r,2*r,2*r,f'ellipse;whiteSpace=wrap;html=1;fillColor={LB};strokeColor={BLUE};fontFamily=Arial;fontSize=12;')
def dst(t,x,y,w):
    cx,cy=q(x,y); return p.v(t,cx-w/2,cy-22,w,44,f'shape=partialRectangle;whiteSpace=wrap;html=1;left=0;right=0;top=1;bottom=1;fillColor={GRN};strokeColor=#000000;strokeWidth=2;fontFamily=Arial;fontSize=12;')
p.v('Trust boundary 1: Internet / server',235,20,790,660,f'rounded=0;whiteSpace=wrap;html=1;fillColor=none;dashed=1;strokeColor={RED};strokeWidth=2;verticalAlign=top;align=right;spacingRight=8;fontColor={RED};fontFamily=Arial;fontSize=12;')
p.v('Trust boundary 2',745,250,255,195,f'rounded=0;whiteSpace=wrap;html=1;fillColor=none;dashed=1;strokeColor={RED};strokeWidth=2;verticalAlign=top;fontColor={RED};fontFamily=Arial;fontSize=12;')
us=p.v('User',30,140,150,60,'rounded=0;whiteSpace=wrap;html=1;fillColor=#F2F2F2;strokeColor=#000000;strokeWidth=2;fontFamily=Arial;fontSize=13;')
ad=p.v('Administrator',30,545,150,60,'rounded=0;whiteSpace=wrap;html=1;fillColor=#F2F2F2;strokeColor=#000000;strokeWidth=2;fontFamily=Arial;fontSize=13;')
p1=circ('1.0<br>Authentication',4.3,5.6); p2=circ('2.0<br>Upload and<br>validation',4.3,3.5); p3=circ('3.0<br>Detection<br>pipeline',8.72,3.35); p4=circ('4.0<br>Result and<br>admin service',4.3,1.25)
d1=dst('D1 User database',7.3,5.6,190); d3=dst('D3 Temporary<br>video storage',6.25,2.35,170); d2=dst('D2 Results and logs',7.5,0.75,210)
p.e(us,p1,'credentials',style='exitX=1;exitY=0.3;entryX=0;entryY=0.4;'); p.e(p1,us,'session token',style='exitX=0;exitY=0.7;entryX=1;entryY=0.8;')
p.e(p1,d1,'account data',style='exitX=1;exitY=0.4;entryX=0;entryY=0.4;'); p.e(d1,p1,style='exitX=0;exitY=0.7;entryX=1;entryY=0.65;')
p.e(us,p2,'video file',style='exitX=0.8;exitY=1;'); p.e(p2,d3,'video'); p.e(d3,p3,'video')
p.e(p3,p4,'score',style='exitX=0.5;exitY=1;entryX=1;entryY=0.4;',pts=[(872,560)],orth=True)
p.e(p4,d2,'result and log entry',style='exitX=1;exitY=0.75;entryX=0;entryY=0.5;'); p.e(p4,us,'result page',style='exitX=0;exitY=0.2;entryX=0.55;entryY=1;'); p.e(ad,p4,'admin requests')
# ---------- Figure 3.8 Misuse case
p=Page('Figure 3.8 Misuse case diagram',1200,960); P.append(p)
S=80; m=lambda x,y:((x+0.3)*S,(11.3-y)*S)
def ov(t,x,y,w,h,fill='#FFFFFF',stroke=BLUE,fc='#000000',fs=11):
    cx,cy=m(x,y); return p.v(t,cx-w*S/2,cy-h*S/2,w*S,h*S,f'ellipse;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};fontColor={fc};fontFamily=Arial;fontSize={fs};')
def actor(t,x,y,color='#000000'):
    cx,cy=m(x,y); return p.v(t,cx-18,cy-60,36,70,f'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;strokeColor={color};fontColor={color};fontStyle=1;strokeWidth=2;fontFamily=Arial;fontSize=13;')
bx,by=m(1.3,10.8); p.v('<b>Deepfake Detection Web Application</b>',bx,by,11.0*S,11.1*S,'rounded=0;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#000000;strokeWidth=2;verticalAlign=top;align=left;spacingLeft=10;fontFamily=Arial;fontSize=13;')
UC={}
for t,y in [('Register',9.8),('Log in',8.6),('View results',7.3),('View history',6.0),('Manage users',4.7),('Upload video',2.6)]: UC[t]=ov(t,3.1,y,2.0,0.7,fs=12)
MC=['Guess or reuse<br>a password','Hijack a<br>session',"View others' results<br>or open admin panel",'Upload a malicious<br>file as a video','Flood the service<br>with uploads','Inject input or trigger<br>revealing errors','Obtain stored<br>videos','Deny an action<br>after doing it']
FT=['Authentication','Session<br>management','Authorisation','Secure file<br>upload','Resource<br>protection','Input validation and<br>error handling','Data protection','Security logging']
TH=[['Log in'],['View results'],['View history','Manage users'],['Upload video'],['Upload video'],[],['Upload video'],['Upload video','Manage users']]
Y=lambda i:9.6-1.22*i
att=actor('Attacker',13.3,4.6,RED)
for i in range(8):
    mc=ov(MC[i],7.0,Y(i),2.95,0.85,fill='#404040',stroke='#000000',fc='#FFFFFF')
    ft=ov(FT[i],10.75,Y(i)+0.27,2.75,0.64)
    p.e(ft,mc,style='exitX=0;exitY=0.5;entryX=0.97;entryY=0.35;',color=GB)
    for u in TH[i]: p.e(mc,UC[u],style='exitX=0;exitY=0.5;entryX=1;entryY=0.5;',dashed=True,color=RED)
    ax,ay=m(12.6,Y(i)-0.3)
    p.e(att,mc,style='exitX=0;exitY=0.5;entryX=0.85;entryY=0.85;',pts=[(ax,m(0,5.0)[1]),(ax,ay)],color='#000000',arrow=False,orth=True)
cx,cy=m(7.0,Y(5)-0.6); p.v('«threatens» all use cases',cx-110,cy-10,220,20,f'text;html=1;align=center;fontColor={RED};fontFamily=Arial;fontSize=11;')
us=actor('User',0.45,8.3); ad=actor('Administrator',0.45,3.7)
for u in ['Register','Log in','View results','View history','Upload video']: p.e(us,UC[u],color='#000000',arrow=False)
for u in ['Log in','Manage users']: p.e(ad,UC[u],color='#000000',arrow=False)
lx,ly=m(1.5,0.05)
p.v('Legend: red dashed arrow = «threatens»; green arrow = «mitigates»; dark oval = misuse case; white oval = use case or security feature',lx,ly-12,10.5*S,24,'text;html=1;align=left;fontFamily=Arial;fontSize=11;')
save(P,'/home/user/FYP1/figures/Chapter3_Figures.drawio'); print('saved',len(P))
