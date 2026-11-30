"""Synthetic subscription (SaaS) customer data for a practice SQL project."""
import sqlite3, random, datetime as dt
random.seed(7); db=sqlite3.connect("churn.db"); c=db.cursor()
c.executescript(open("schema.sql").read())
plans={"Basic":9,"Pro":29,"Business":79}; chans=["Organic","Ads","Referral","Email"]
start=dt.date(2024,1,1); rows=[]; tick=[]; pays=[]
for i in range(1,5001):
    plan=random.choices(list(plans),[.55,.33,.12])[0]; ch=random.choice(chans)
    s=start+dt.timedelta(days=random.randint(0,600))
    base={"Basic":.045,"Pro":.025,"Business":.012}[plan]*(1.4 if ch=="Ads" else 1)
    n_t=random.choices([0,1,2,3,5],[.4,.25,.15,.12,.08])[0]
    base*= (1+.35*n_t)
    life=0; churn=None
    while life<24:
        life+=1
        if random.random()<base: churn=s+dt.timedelta(days=30*life); break
    if churn and churn>dt.date(2025,11,30): churn=None
    rows.append((i,s.isoformat(),plan,ch,random.choice(["US","UK","DE","FR","MA","CA"]),churn.isoformat() if churn else None))
    for t in range(n_t): tick.append((i,(s+dt.timedelta(days=random.randint(5,300))).isoformat(),random.choice(["billing","bug","how-to"])))
    end=churn or dt.date(2025,11,30); d=s
    while d<end: pays.append((i,d.isoformat(),plans[plan])); d+=dt.timedelta(days=30)
c.executemany("INSERT INTO customers VALUES(?,?,?,?,?,?)",rows)
c.executemany("INSERT INTO tickets(customer_id,created_at,topic) VALUES(?,?,?)",tick)
c.executemany("INSERT INTO payments(customer_id,paid_at,amount) VALUES(?,?,?)",pays)
db.commit()
