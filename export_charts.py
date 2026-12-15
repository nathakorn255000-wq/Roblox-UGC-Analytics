"""Generate reproducible, 300-DPI static analytics visuals."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from data_loader import load_data
from analysis import product_metrics, summarize, distribution, rank_products

OUT = Path(__file__).parent / "exports"
OUT.mkdir(exist_ok=True)
BG="#0B1020"; PANEL="#151D32"; TEXT="#EDF2FF"; MUTED="#A8B6D4"; BLUE="#49A9FF"; PURPLE="#8972FF"; GREEN="#43D9B0"; RED="#FF788E"
COLORS=[PURPLE,BLUE,GREEN,"#E8B95C","#AEB7FF","#F58CC9","#20B6C8","#B485EE","#6A81BD","#F99C72","#475675"]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"text.color":TEXT,"axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":TEXT,"figure.facecolor":BG,"axes.facecolor":BG,"savefig.facecolor":BG})
o,p,c=load_data(); rows=product_metrics(o,p); m=summarize(o,p,c)
def short(s):
    return "Don Quixote" if s.startswith("Don Quixote") else s

def title(fig, heading, sub):
    fig.text(.055,.94,heading,fontsize=25,weight="bold")
    fig.text(.055,.885,sub,fontsize=11,color=MUTED)
    fig.text(.055,.035,"Source: Roblox Creator Analytics | screenshot-verified | date range unconfirmed",fontsize=9,color=MUTED)
def save(fig,name):
    fig.savefig(OUT/name,dpi=300); plt.close(fig)
def base(heading,sub):
    fig=plt.figure(figsize=(12,7)); title(fig,heading,sub)
    return fig
def bars(fig,ax,labels,values,color,unit=None,percent=False):
    ypos=np.arange(len(values))
    ax.barh(ypos,values,color=color,height=.57)
    ax.set_yticks(ypos); ax.set_yticklabels(labels); ax.invert_yaxis()
    low=min(0,min(values)); high=max(values); span=high-low or 1
    ax.set_xlim(low-span*.19 if low < 0 else 0, high+span*.25)
    for y,v in zip(ypos,values):
        label=f"{v:+.1f}%" if percent else (f"{v:.1f}%" if unit=="%" else f"{v:,}")
        ax.text(v+span*.02 if v>=0 else v-span*.02,y,label,va="center",ha="left" if v>=0 else "right",fontsize=11,weight="bold")
    ax.axvline(0,color="#52617F",lw=.8)
    ax.grid(axis="x",color="#253049",lw=.65); ax.set_axisbelow(True)
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.tick_params(length=0)
    if unit and unit!="%": ax.set_xlabel(unit)
    if percent: ax.set_xlabel("Reported sales change (%)")
def product_bar(metric,heading,filename,unit):
    sorted_rows=rank_products(rows,metric)
    fig=base(heading,"Ranking limited to 10 visible product rows")
    bars(fig,fig.add_axes([.29,.14,.65,.67]),[short(r["product"]) for r in sorted_rows],[r[metric] for r in sorted_rows],[PURPLE]+[BLUE]*9,unit)
    save(fig,filename)
product_bar("units_sold","Top 10 product sales","product_sales.png","Units sold")
product_bar("revenue_robux","Top 10 product revenue","product_revenue.png","Robux")

labels,values=distribution(o,p)
fig=base("Revenue distribution","Share of total reported business revenue | 38 unseen items shown only as aggregate")
ax=fig.add_axes([.04,.12,.51,.69]); ax.pie(values,startangle=90,counterclock=False,colors=COLORS,wedgeprops={"width":.34,"edgecolor":BG,"linewidth":1.5})
ax.text(0,.10,"121,479",ha="center",fontsize=27,weight="bold"); ax.text(0,-.13,"ROBUX",ha="center",fontsize=11,color=MUTED)
for i,(label,value,col) in enumerate(zip(labels,values,COLORS)):
    y=.79-i*.052
    fig.text(.59,y,"●",color=col,fontsize=13); fig.text(.62,y,short(label),fontsize=11)
    fig.text(.94,y,f"{value/o['total_revenue']*100:.1f}%",ha="right",weight="bold",fontsize=11)
fig.text(.60,.17,"Miku contributes 46.83% of total.",color=PURPLE,weight="bold",fontsize=12)
save(fig,"revenue_distribution.png")

growth=rank_products(rows,"sales_growth_pct")
fig=base("Product sales growth","Reported comparison percentage | previous comparison window not verified")
bars(fig,fig.add_axes([.29,.14,.65,.67]),[short(r["product"]) for r in growth],[r["sales_growth_pct"] for r in growth],[GREEN if r["sales_growth_pct"]>=0 else RED for r in growth],percent=True)
save(fig,"product_growth.png")

fig=base("Miku | global market distribution","Country breakdown for Miku only; exact measure not stated by source")
bars(fig,fig.add_axes([.25,.19,.67,.62]),[x["country"] for x in c],[x["percentage"] for x in c],[PURPLE]+[BLUE]*9,unit="%")
fig.text(.25,.105,"Top 3: 56.4%  |  10 shown: 73.3%  |  Other countries: ≈26.7%",fontsize=13,weight="bold",color=GREEN)
save(fig,"global_market.png")

# Static dashboard overview for the printed portfolio (not a browser screenshot).
fig=plt.figure(figsize=(14,8)); title(fig,"UGC Business Analytics","BUSINESS OVERVIEW  /  VERIFIED SNAPSHOT")
for i,(caption,value,delta) in enumerate([
    ("TOTAL REVENUE","121,479","Robux  |  -17.3%"),("UNITS SOLD","6,874","-16.4%"),("LISTED PRODUCTS","48","10 individual rows verified"),
    ("BEST SELLING","Miku","3,176 units"),("COMMUNITY VISITS","2,249","-26.7%"),("UNIQUE VISITORS","975","-26.0%")]):
    x=.055+(i%3)*.30; y=.70-(i//3)*.15
    a=fig.add_axes([x,y,.28,.125]);a.set_facecolor(PANEL);a.set_xticks([]);a.set_yticks([])
    for spine in a.spines.values():spine.set_color("#273451")
    a.text(.06,.78,caption,transform=a.transAxes,fontsize=9,color=MUTED,weight="bold")
    a.text(.06,.35,value,transform=a.transAxes,fontsize=23,weight="bold")
    a.text(.06,.10,delta,transform=a.transAxes,fontsize=10,color=RED if "-" in delta else BLUE)
fig.text(.055,.50,"REVENUE CONCENTRATION",weight="bold",fontsize=12)
ax=fig.add_axes([.055,.15,.37,.31]);ax.pie([values[0],sum(values[1:10]),values[10]],colors=[PURPLE,BLUE,"#475675"],startangle=90,counterclock=False,wedgeprops={"width":.33,"edgecolor":BG});ax.text(0,0,"46.83%\nMIKU",ha="center",va="center",weight="bold",fontsize=17)
fig.text(.06,.09,"Miku   •   Other visible   •   Unseen aggregate",fontsize=9,color=MUTED)
fig.text(.53,.50,"TOP 5 VISIBLE PRODUCTS BY SALES",weight="bold",fontsize=12)
top=rank_products(rows,"units_sold")[:5]
bars(fig,fig.add_axes([.63,.14,.29,.30]),[short(r["product"]) for r in top],[r["units_sold"] for r in top],[PURPLE]+[BLUE]*4,unit="Units")
fig.text(.53,.085,"Average revenue / sale: 17.67 Robux",color=GREEN,weight="bold")
save(fig,"dashboard.png")

fig=base("Data processing workflow","From verified screenshot evidence to explainable business decisions")
steps=[("01  COLLECT","4 screenshots\nManually verify values"),("02  STRUCTURE","3 CSV files\nPreserve raw scope"),("03  VALIDATE","Reject blanks, duplicates\nand invalid numbers"),("04  CALCULATE","Share, ranking, average\nResiduals, concentration"),("05  VISUALIZE","Plotly + Matplotlib\nDashboard and exports"),("06  DECIDE","Separate findings\nfrom hypotheses")]
for i,(head,body) in enumerate(steps):
    x=.055+(i%3)*.31; y=.53-(i//3)*.30
    a=fig.add_axes([x,y,.28,.22]);a.set_facecolor(PANEL);a.set_xticks([]);a.set_yticks([])
    for sp in a.spines.values():sp.set_color("#314261")
    a.text(.07,.73,head,color=PURPLE,weight="bold",fontsize=14)
    a.text(.07,.23,body,fontsize=12,linespacing=1.45)
    if i%3<2:fig.text(x+.285,y+.09,"→",fontsize=22,color=BLUE)
fig.text(.055,.13,"No daily reconstruction  •  No individual estimates for unseen products  •  No unreliable prediction",color=GREEN,fontsize=11)
save(fig,"data_workflow.png")

fig=base("Python | revenue contribution","Readable code example with a verified denominator")
ax=fig.add_axes([.055,.18,.89,.64]);ax.set_facecolor(PANEL);ax.set_xticks([]);ax.set_yticks([])
for sp in ax.spines.values():sp.set_color("#314261")
code=[
("import pandas as pd",PURPLE),
('df = pd.read_csv("data/product_sales.csv")',TEXT),
("# Use the full reported business revenue.",GREEN),
('total = 121479',BLUE),
('df["share_pct"] = df["revenue_robux"] / total * 100',TEXT),
('df = df.sort_values("share_pct", ascending=False)',TEXT),
('print(df[["product", "share_pct"]])',TEXT)]
for i,(line,col) in enumerate(code):ax.text(.045,.86-i*.105,line,fontfamily="monospace",fontsize=15,color=col)
fig.text(.055,.105,"Result: Miku = 56,894 / 121,479 × 100 = 46.83%",weight="bold",color=GREEN,fontsize=13)
save(fig,"python_code.png")

fig=base("Business insights","Verified observations vs. hypotheses to test")
for x,heading,items,color in [
(.055,"VERIFIED FINDINGS",["Miku accounts for 46.83% of revenue.","Top 3 visible items account for 59.89%.","Mejiro sales growth: +381.3%.","Miku sales growth: -34.9%.","US share of Miku country breakdown: 39.6%."],BLUE),
(.515,"HYPOTHESES TO TEST",["Diversify original product designs.","Compare launches on equal time windows.","Trial English / Spanish / Portuguese localization.","Track impressions, price and costs.","Measure outcomes before scaling."],PURPLE)]:
    a=fig.add_axes([x,.17,.43,.63]);a.set_facecolor(PANEL);a.set_xticks([]);a.set_yticks([])
    for sp in a.spines.values():sp.set_color("#314261")
    a.text(.06,.86,heading,color=color,weight="bold",fontsize=15)
    for i,item in enumerate(items):a.text(.06,.71-i*.12,"• "+item,fontsize=11,color=TEXT)
fig.text(.055,.095,"Growth does not prove causation. A single snapshot is insufficient for a reliable forecast.",color=GREEN,fontsize=11)
save(fig,"business_insights.png")
print("Exported",len(list(OUT.glob("*.png"))),"PNG files at 300 DPI.")


