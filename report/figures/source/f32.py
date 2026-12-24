import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']='DejaVu Sans'
T=[('Phase 1: Proposal and supervisor meetings',1,1,3),('Phase 1: Literature review and research gap',1,4,9),('Phase 1: Proposal defence',1,6,7),
('Phase 2: Requirements (functional and security)',2,8,10),('Phase 2: Dataset access and environment setup',2,8,10),('Phase 2: System design, threat model and misuse cases',2,9,11),
('Phase 3: Version 1 prototype (FYP1)',3,10,13),('Phase 3: Version 2 (FYP2)',3,15,19),('Phase 3: Version 3 (FYP2)',3,19,23),
('Phase 4: Model evaluation',4,22,25),('Phase 4: Security testing',4,23,25),('Phase 4: User acceptance testing',4,25,26),
('Phase 5: FYP1 report and presentation',5,12,14),('Phase 5: FYP2 report, presentation and demonstration',5,26,28)]
C={1:'#2F5496',2:'#5B9BD5',3:'#BF9000',4:'#548235',5:'#7F7F7F'}
fig,ax=plt.subplots(figsize=(11,5.6))
n=len(T)
for i,(t,p,a,b) in enumerate(T):
    y=n-1-i; ax.barh(y,b-a+1,left=a-0.5,height=0.6,color=C[p],edgecolor='black',lw=0.5)
ax.set_yticks(range(n)); ax.set_yticklabels([t[0] for t in T][::-1],fontsize=8.5)
ax.set_xticks(range(1,29)); ax.set_xticklabels([str(w) for w in range(1,15)]*2,fontsize=8)
ax.set_xlim(0.5,28.5); ax.set_ylim(-0.7,n+0.6)
ax.axvline(14.5,color='black',lw=1.5)
for w in range(1,29): ax.axvline(w+0.5,color='#D9D9D9',lw=0.5,zorder=0)
ax.text(7.5,n+0.1,'FYP1 (weeks 1–14)',ha='center',fontsize=10,weight='bold'); ax.text(21.5,n+0.1,'FYP2 (weeks 1–14)',ha='center',fontsize=10,weight='bold')
ax.set_xlabel('Week',fontsize=9)
for s in ['top','right']: ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig('fig3_2.png',dpi=300); print('ok')
