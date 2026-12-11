from pathlib import Path
import pandas as pd
p=Path(__file__).parent
d=pd.read_csv(p/'raw_orders.csv').drop_duplicates('order_id').dropna()
assert (d.quantity>0).all()
d[['customer_id']].drop_duplicates().to_csv(p/'dim_customer.csv',index=False)
d[['order_id','customer_id','order_date','quantity','unit_price','revenue']].to_csv(p/'fact_orders.csv',index=False)
print(len(d),'valid orders')
