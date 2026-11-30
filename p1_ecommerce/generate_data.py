"""Generates a SYNTHETIC e-commerce orders dataset (~100k rows) with realistic mess.
All data is simulated for a practice project. No real company or customer."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
N = 155_000
cats = {"Electronics":(120,60),"Home & Kitchen":(45,20),"Fashion":(38,18),"Beauty":(25,10),"Sports":(55,25),"Books":(14,5)}
cat_p = [0.18,0.22,0.24,0.14,0.12,0.10]
countries = ["US","UK","Germany","France","Canada","Morocco","Spain"]
c_p = [0.38,0.15,0.12,0.10,0.10,0.07,0.08]
n_cust = 22000
dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0,365,N),unit="D")
# seasonality: boost Nov/Dec
keep = np.ones(N,bool)
m = dates.month
boost = np.where(np.isin(m,[11,12]),1.0,np.where(np.isin(m,[6,7]),0.7,0.55))
keep = rng.random(N) < boost
dates = dates[keep]; n=len(dates)
cat = rng.choice(list(cats),n,p=cat_p)
price = np.array([max(3,rng.normal(*cats[c])) for c in cat]).round(2)
qty = rng.choice([1,2,3,4],n,p=[.7,.2,.07,.03])
df = pd.DataFrame({"order_id":np.arange(100000,100000+n),"order_date":dates,
 "customer_id":rng.integers(1,n_cust,n),"category":cat,"unit_price":price,"quantity":qty,
 "country":rng.choice(countries,n,p=c_p),"discount_pct":rng.choice([0,5,10,20],n,p=[.6,.2,.15,.05])})
# add mess
df.loc[rng.choice(n,int(n*.03),replace=False),"unit_price"]=np.nan
df.loc[rng.choice(n,int(n*.02),replace=False),"country"]=None
df.loc[rng.choice(n,int(n*.01),replace=False),"quantity"]=-1
df["category"]=df["category"].where(rng.random(n)>.04, df["category"].str.upper())
df["country"]=df["country"].where(rng.random(n)>.03, df["country"].str.lower())
df=pd.concat([df,df.sample(int(n*.01),random_state=1)])  # duplicates
df["order_date"]=df["order_date"].dt.strftime("%Y-%m-%d")
df.sample(frac=1,random_state=3).to_csv("orders_raw.csv",index=False)
print(len(df),"rows")
