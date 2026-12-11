import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.metrics import roc_auc_score, f1_score, mean_absolute_error
import optuna

def data():
 r=np.random.default_rng(42); n=600
 return pd.DataFrame({'month':pd.date_range('2020-01-01',periods=60,freq='MS').repeat(10),'region':r.choice(['North','South','West'],n),'sales':r.lognormal(7,.5,n).round(2),'cost':r.uniform(100,700,n).round(2)})

def forecast():
 r=np.random.default_rng(42); t=np.arange(96); d=pd.DataFrame({'inflation':4+.015*t+r.normal(0,.5,96),'unemployment':6-.01*t+r.normal(0,.4,96),'growth':5+r.normal(0,1,96)},index=pd.date_range('2017-01-01',periods=96,freq='MS'))
 train=d.iloc[:-12]; test=d.iloc[-12:]; z=(d-train.mean())/train.std(); d['risk']=(z.inflation+z.unemployment-z.growth)/3
 model=ExponentialSmoothing(train.inflation,trend='add').fit(); pred=model.forecast(12)
 return d,pred,{'holdout_mae':float(mean_absolute_error(test.inflation,pred)),'naive_mae':float(mean_absolute_error(test.inflation,np.repeat(train.inflation.iloc[-1],12))),'pearson_r':float(stats.pearsonr(train.inflation,train.growth).statistic),'pearson_p':float(stats.pearsonr(train.inflation,train.growth).pvalue),'residual_normality_p':float(stats.shapiro(model.resid).pvalue)}

def credit():
 r=np.random.default_rng(42); n=1200; x=pd.DataFrame({'income':r.lognormal(10,.5,n),'debt':r.lognormal(8,1,n),'late_payments':r.poisson(1.4,n)}); x['debt_ratio']=x.debt/x.income; y=r.binomial(1,1/(1+np.exp(-(-2+3*x.debt_ratio+.65*x.late_payments))))
 a,b,c,d=train_test_split(x,y,test_size=.25,stratify=y,random_state=42)
 def objective(trial):
  m=RandomForestClassifier(n_estimators=trial.suggest_int('n_estimators',30,90),max_depth=trial.suggest_int('max_depth',2,8),min_samples_leaf=trial.suggest_int('min_samples_leaf',3,15),random_state=42,n_jobs=1)
  return cross_val_score(m,a,c,cv=StratifiedKFold(3,shuffle=True,random_state=42),scoring='roc_auc').mean()
 optuna.logging.set_verbosity(optuna.logging.WARNING); s=optuna.create_study(direction='maximize',sampler=optuna.samplers.TPESampler(seed=42)); s.optimize(objective,n_trials=8)
 from sklearn.pipeline import make_pipeline
 from sklearn.preprocessing import StandardScaler
 baseline=make_pipeline(StandardScaler(),LogisticRegression()).fit(a,c); m=RandomForestClassifier(**s.best_params,random_state=42).fit(a,c)
 stability=[float(cross_val_score(RandomForestClassifier(**s.best_params,random_state=i),a,c,cv=StratifiedKFold(3,shuffle=True,random_state=i),scoring='roc_auc').mean()) for i in [1,2,3]]
 return {'baseline_auc':float(roc_auc_score(d,baseline.predict_proba(b)[:,1])),'holdout_auc':float(roc_auc_score(d,m.predict_proba(b)[:,1])),'holdout_f1':float(f1_score(d,m.predict(b))),'cv_stability':stability,'best_params':s.best_params},pd.Series(m.feature_importances_,index=x.columns)

def anomalies():
 d=data(); d.loc[[2,10,40],'sales']*=15; d['z_flag']=abs(stats.zscore(d.sales))>3; q1,q3=d.sales.quantile([.25,.75]); d['iqr_flag']=(d.sales>q3+1.5*(q3-q1))|(d.sales<q1-1.5*(q3-q1)); d['ml_flag']=IsolationForest(contamination=.03,random_state=42).fit_predict(d[['sales','cost']])==-1; d['risk_votes']=d[['z_flag','iqr_flag','ml_flag']].sum(axis=1); return d
