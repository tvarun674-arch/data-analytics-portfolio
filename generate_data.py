from pathlib import Path
import random
import pandas as pd
r=random.Random(42)
p=Path(__file__).parent
orders=[]
for i in range(1000):
 q=r.randint(1,5); price=r.randint(10,200)
 orders.append(dict(order_id=i+1,customer_id=r.randint(1,300),order_date=f"2025-{r.randint(1,12):02d}-{r.randint(1,28):02d}",region=r.choice(["North","South","East","West"]),quantity=q,unit_price=price,revenue=q*price))
d=pd.DataFrame(orders)
d.to_csv(p/'01_ecommerce/orders.csv',index=False)
pd.concat([d,d.head(20)]).to_csv(p/'02_etl/raw_orders.csv',index=False)
events=[]
for i in range(500):
 for event,prob in [('signup',1),('view',.85),('cart',.55),('purchase',.65)]:
  if r.random()>prob: break
  events.append(dict(user_id=i,event=event))
pd.DataFrame(events).to_csv(p/'03_product/events.csv',index=False)
customers=[]
for i in range(1000):
 tenure=r.randint(1,72); monthly=r.randint(20,100); tickets=r.randint(0,8)
 churn=int(r.random()<max(.05,min(.9,.3-tenure*.004+tickets*.06)))
 customers.append(dict(tenure=tenure,monthly_charge=monthly,support_tickets=tickets,churn=churn))
pd.DataFrame(customers).to_csv(p/'04_churn/customers.csv',index=False)
print("Synthetic datasets generated")
