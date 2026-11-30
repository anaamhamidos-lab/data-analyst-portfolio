import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.gridspec as gs
df=pd.read_csv("../p1_ecommerce/orders_clean.csv",parse_dates=["order_date","month"])
rev=df.revenue.sum(); orders=len(df); cust=df.customer_id.nunique(); aov=rev/orders
fig=plt.figure(figsize=(16,9),facecolor="#f3f4f6"); g=gs.GridSpec(3,4,figure=fig,height_ratios=[.55,2,2],hspace=.45,wspace=.3)
fig.suptitle("Sales Dashboard 2025 (synthetic data, practice project)",fontsize=18,fontweight="bold",x=.02,ha="left")
for i,(t,v) in enumerate([("Net revenue",f"${rev/1e6:.2f}M"),("Orders",f"{orders:,}"),("Customers",f"{cust:,}"),("Avg order value",f"${aov:,.0f}")]):
    a=fig.add_subplot(g[0,i]); a.axis("off"); a.add_patch(plt.Rectangle((0,0),1,1,color="white",transform=a.transAxes))
    a.text(.5,.62,v,ha="center",fontsize=24,fontweight="bold",color="#1d4e89"); a.text(.5,.15,t,ha="center",fontsize=12,color="#555")
a=fig.add_subplot(g[1,:3]); m=df.groupby("month").revenue.sum(); a.plot(m.index,m.values/1e3,marker="o",color="#e07a1f"); a.set_title("Monthly revenue ($K)"); a.grid(alpha=.3)
a=fig.add_subplot(g[1,3]); c=df.groupby("category").revenue.sum().sort_values(); a.barh(c.index,c.values/1e3,color="#2a6f97"); a.set_title("Revenue by category ($K)")
a=fig.add_subplot(g[2,:2]); k=df.groupby("country").revenue.sum().sort_values(ascending=False); a.bar(k.index,k.values/1e3,color="#468c6a"); a.set_title("Revenue by country ($K)")
a=fig.add_subplot(g[2,2:]); p=df.pivot_table(index="category",columns=df.month.dt.quarter,values="revenue",aggfunc="sum")/1e3
im=a.imshow(p.values,cmap="Blues",aspect="auto"); a.set_xticks(range(4)); a.set_xticklabels(["Q1","Q2","Q3","Q4"]); a.set_yticks(range(len(p))); a.set_yticklabels(p.index); a.set_title("Category x quarter heatmap ($K)")
for i in range(p.shape[0]):
    for j in range(4): a.text(j,i,f"{p.values[i,j]:.0f}",ha="center",va="center",fontsize=9)
fig.savefig("sales_dashboard.png",dpi=110,facecolor=fig.get_facecolor())
