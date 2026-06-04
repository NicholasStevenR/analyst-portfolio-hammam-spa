import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
SEED=5107
OUT=os.path.join(os.path.dirname(__file__),"chart_p2.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng=np.random.default_rng(SEED)
months=np.arange(1,25)
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY)
for ax in [ax1,ax2]: ax.set_facecolor(LGREY)
ax1.plot(months,rng.normal(0,1,24).cumsum()+50,color=NAVY,label="Metric")
ax1.set_title("Analytics Dashboard seed=5107",fontsize=9,color=NAVY)
ax2.bar(months,abs(rng.normal(0,10,24)),color=TEAL,alpha=0.8)
ax2.set_xlabel("Month",fontsize=7)
for ax in [ax1,ax2]: ax.tick_params(labelsize=6)
plt.tight_layout()
plt.savefig(OUT,dpi=150,bbox_inches="tight")
plt.close()
