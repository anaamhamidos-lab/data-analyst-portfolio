import pandas as pd, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns, json
sns.set_theme(style="whitegrid")
df = pd.read_csv("orders_raw.csv", parse_dates=["order_date"])
log = {"raw_rows": len(df)}
# --- cleaning
df = df.drop_duplicates(); log["after_dedupe"]=len(df)
df["category"]=df["category"].str.title().replace({"Home & Kitchen":"Home & Kitchen"})
df["country"]=df["country"].str.strip().str.upper().replace({"US":"US","UK":"UK"})
df["country"]=df["country"].fillna("Unknown")
log["neg_qty_dropped"]=int((df.quantity<=0).sum()); df=df[df.quantity>0]
log["missing_price"]=int(df.unit_price.isna().sum())
df["unit_price"]=df.groupby("category")["unit_price"].transform(lambda s:s.fillna(s.median()))
df["revenue"]=df.unit_price*df.quantity*(1-df.discount_pct/100)
df["month"]=df.order_date.dt.to_period("M").dt.to_timestamp()
log["clean_rows"]=len(df); log["total_revenue"]=round(df.revenue.sum())
# --- analysis
cat=df.groupby("category").agg(revenue=("revenue","sum"),orders=("order_id","count"),aov=("revenue","mean")).sort_values("revenue",ascending=False)
mon=df.groupby("month").revenue.sum()
ctry=df.groupby("country").revenue.sum().sort_values(ascending=False)
disc=df.groupby("discount_pct").agg(orders=("order_id","count"),aov=("revenue","mean"),avg_qty=("quantity","mean"))
# RFM
snap=df.order_date.max()+pd.Timedelta(days=1)
rfm=df.groupby("customer_id").agg(recency=("order_date",lambda s:(snap-s.max()).days),freq=("order_id","count"),monetary=("revenue","sum"))
rfm["R"]=pd.qcut(rfm.recency,4,labels=[4,3,2,1]).astype(int)
rfm["F"]=pd.qcut(rfm.freq.rank(method="first"),4,labels=[1,2,3,4]).astype(int)
rfm["M"]=pd.qcut(rfm.monetary.rank(method="first"),4,labels=[1,2,3,4]).astype(int)
def seg(r):
    if r.R>=3 and r.F>=3 and r.M>=3: return "Champions"
    if r.R>=3 and r.F>=2: return "Loyal / Active"
    if r.R<=2 and r.F>=3: return "At risk (were good)"
    if r.R<=2: return "Lapsed"
    return "New / Low"
rfm["segment"]=rfm.apply(seg,axis=1)
sg=rfm.groupby("segment").agg(customers=("monetary","size"),revenue=("monetary","sum")).sort_values("revenue",ascending=False)
sg["rev_share_%"]=(sg.revenue/sg.revenue.sum()*100).round(1); sg["cust_share_%"]=(sg.customers/sg.customers.sum()*100).round(1)
# --- charts
def save(n): plt.tight_layout(); plt.savefig(f"charts/{n}.png",dpi=130); plt.close()
cat.revenue.plot.barh(figsize=(7,4),color="#2a6f97",title="Revenue by category (synthetic data)").invert_yaxis(); save("1_category_revenue")
mon.plot(figsize=(8,4),marker="o",color="#e07a1f",title="Monthly revenue 2025"); plt.ylabel("Revenue"); save("2_monthly_revenue")
ctry.plot.bar(figsize=(7,4),color="#468c6a",title="Revenue by country"); save("3_country_revenue")
sg["customers"].plot.pie(figsize=(5.5,5.5),autopct="%1.0f%%",title="Customer segments (RFM)",ylabel=""); save("4_segments")
disc.aov.plot.bar(figsize=(6,4),color="#8d5a97",title="Avg order value by discount %"); plt.xlabel("Discount %"); save("5_discount_aov")
# --- numbers for insights
ins={"log":log,"top_cat":cat.index[0],"top_cat_share":round(cat.revenue.iloc[0]/cat.revenue.sum()*100,1),
 "best_month":str(mon.idxmax())[:7],"best_month_rev":round(mon.max()),"worst_month":str(mon.idxmin())[:7],"worst_month_rev":round(mon.min()),
 "nd_share":round(mon[mon.index.month.isin([11,12])].sum()/mon.sum()*100,1),
 "top_country":ctry.index[0],"top_country_share":round(ctry.iloc[0]/ctry.sum()*100,1),
 "champ_cust_share":float(sg.loc["Champions","cust_share_%"]) if "Champions" in sg.index else None,
 "champ_rev_share":float(sg.loc["Champions","rev_share_%"]) if "Champions" in sg.index else None,
 "disc_aov":disc.aov.round(2).to_dict(),"cat_table":cat.round(1).reset_index().to_dict("records"),
 "seg_table":sg.round(1).reset_index().to_dict("records")}
json.dump(ins,open("results.json","w"),indent=1,default=str)
df.to_csv("orders_clean.csv",index=False)
print(json.dumps(ins,indent=1,default=str))
