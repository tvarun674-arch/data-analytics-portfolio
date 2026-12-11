from pathlib import Path
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
p=Path(__file__).parent
d=pd.read_csv(p/'customers.csv')
X=d.drop(columns='churn');y=d.churn
a,b,c,e=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
m=LogisticRegression(max_iter=1000).fit(a,c)
(p/'metrics.txt').write_text(classification_report(e,m.predict(b)))
