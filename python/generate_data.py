"""Generate a star-schema sales dataset for the Power BI dashboard project."""
import csv, random, datetime as dt, os
random.seed(7)
BASE = "../data"
os.makedirs(BASE, exist_ok=True)

# ---- dim_product: list price + unit cost (drives margin) ----
prods = []
cat = {"Laptops":[("UltraBook 14",1199,820),("ProBook 16",1699,1180),("Budget Notebook",549,360)],
       "Monitors":[("27\" 4K Monitor",399,250),("34\" Ultrawide",699,470),("24\" Office Monitor",159,95)],
       "Accessories":[("Wireless Keyboard",59,24),("Ergo Mouse",45,17),("USB-C Dock",129,62),("Laptop Stand",39,14)],
       "Networking":[("Wi-Fi 6 Router",149,78),("Mesh System 3pk",329,190),("Network Switch 8pt",89,44)],
       "Storage":[("1TB NVMe SSD",109,58),("2TB External HDD",79,41),("512GB USB Drive",49,19)]}
pid = 1
for c, items in cat.items():
    for n, price, cost in items:
        prods.append((pid, n, c, price, cost)); pid += 1
with open(f"{BASE}/dim_product.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["product_id","product_name","category","list_price","unit_cost"]); w.writerows(prods)

# ---- dim_customer with geo for map visuals ----
cust_geo=[("New York","NY","East",40.71,-74.01),("Boston","MA","East",42.36,-71.06),
 ("Philadelphia","PA","East",39.95,-75.17),("Atlanta","GA","South",33.75,-84.39),
 ("Miami","FL","South",25.76,-80.19),("Houston","TX","South",29.76,-95.37),
 ("Dallas","TX","South",32.78,-96.80),("Chicago","IL","Central",41.88,-87.63),
 ("Minneapolis","MN","Central",44.98,-93.27),("Denver","CO","Central",39.74,-104.99),
 ("Seattle","WA","West",47.61,-122.33),("San Francisco","CA","West",37.77,-122.42),
 ("Los Angeles","CA","West",34.05,-118.24),("Portland","OR","West",45.52,-122.68)]
segs=["SMB","SMB","Enterprise","Mid-Market","Mid-Market"]
comp=["Acme","Globex","Initech","Umbrella","Stark","Wayne","Wonka","Hooli","Pied Piper","Vandelay",
 "Soylent","Massive Dynamic","Cyberdyne","Gekko","Bluth","Dunder Mifflin","Sterling","Prestige"]
custs=[]
for cid in range(1,141):
    g=random.choice(cust_geo)
    name=f"{random.choice(comp)} {random.choice(['Inc','LLC','Corp','Group','Co'])} #{cid}"
    custs.append((cid,name,random.choice(segs),g[0],g[1],g[2],g[3],g[4]))
with open(f"{BASE}/dim_customer.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["customer_id","customer_name","segment","city","state","region","latitude","longitude"]); w.writerows(custs)

# ---- dim_salesperson + annual quota targets ----
reps=[(1,"Andre Jackson","East",520000),(2,"Maria Lopez","East",480000),
 (3,"Wei Chen","South",560000),(4,"Fatima Ali","South",500000),
 (5,"Ivan Petrov","Central",460000),(6,"Sofia Rossi","Central",440000),
 (7,"Grace Kim","West",600000),(8,"Marcus Webb","West",540000)]
with open(f"{BASE}/dim_salesperson.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["salesperson_id","salesperson_name","region","annual_target"]); w.writerows(reps)
reps_by_region={}
for r in reps: reps_by_region.setdefault(r[2],[]).append(r[0])

# ---- fact_sales: 2024-2025, ~12% YoY volume growth + monthly seasonality ----
rows=[]; sid=1
season={1:.90,2:.85,3:1.00,4:1.00,5:1.05,6:1.10,7:.95,8:.95,9:1.15,10:1.10,11:1.35,12:1.25}
base_orders=270   # baseline orders/month in 2024
for year in (2024,2025):
    yr_factor=1.0 if year==2024 else 1.12   # 12% more volume in 2025
    for month in range(1,13):
        n=int(base_orders*season[month]*yr_factor)
        for _ in range(n):
            day=random.randint(1,28)
            d=dt.date(year,month,day)
            cust=random.choice(custs)
            rep=random.choice(reps_by_region[cust[5]])
            p=random.choice(prods)
            qty=random.choices([1,2,3,5,10],weights=[40,25,18,12,5])[0]
            disc=random.choices([0,0,0.05,0.10],weights=[60,20,12,8])[0]
            sales=round(p[3]*qty*(1-disc),2)
            cost=round(p[4]*qty,2)
            rows.append((sid,d.isoformat(),p[0],cust[0],rep,qty,disc,sales,cost,round(sales-cost,2))); sid+=1
with open(f"{BASE}/fact_sales.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["sale_id","order_date","product_id","customer_id","salesperson_id","quantity","discount","sales_amount","cost_amount","profit_amount"]); w.writerows(rows)

tot=sum(r[7] for r in rows)
print(f"products={len(prods)} customers={len(custs)} reps={len(reps)} sales_rows={len(rows)} total_sales=${tot:,.0f}")