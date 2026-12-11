from pathlib import Path
import pandas as pd
p=Path(__file__).parent
d=pd.read_csv(p/'events.csv')
counts=d.groupby('event').user_id.nunique().reindex(['signup','view','cart','purchase']).fillna(0)
report=pd.DataFrame({'users':counts,'signup_conversion':counts/counts.iloc[0]})
report.to_csv(p/'funnel.csv')
print(report)
