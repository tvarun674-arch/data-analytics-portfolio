import streamlit as st
import pandas as pd
from core import data,forecast,credit,anomalies
from copilot import analyze,explain,QUERIES
st.set_page_config(page_title='Applied AI Analytics Portfolio',layout='wide'); st.title('Applied AI & Data Analytics | Portfolio'); st.caption('Synthetic demonstration data; not real economic or credit decisions.')
page=st.sidebar.radio('Project',['Analytics Copilot','Economic Forecasting','Credit Risk','Anomaly Detection'])
if page=='Analytics Copilot':
 f=st.file_uploader('CSV with region, month, sales, cost',type='csv'); d=pd.read_csv(f) if f else data(); q=st.selectbox('Approved question',list(QUERIES)); provider=st.selectbox('Explanation provider',['Offline','OpenAI','Gemini']); st.caption('External providers receive aggregate results only. Choose offline for private data. AI text is not independently verified.')
 if st.button('Analyze'):
  try:
   result,quality=analyze(d,q); st.json(quality); st.dataframe(result); st.write(explain(result,provider))
  except Exception as e: st.error(str(e))
elif page=='Economic Forecasting':
 d,p,m=forecast(); st.line_chart(d); st.line_chart(pd.DataFrame({'actual':d.inflation,'holdout_forecast':p})); st.json(m)
elif page=='Credit Risk':
 if st.button('Train and evaluate models'):
  m,i=credit(); st.json(m); st.bar_chart(i)
else:
 d=anomalies(); st.metric('Flagged by at least one method',int((d.risk_votes>0).sum())); st.bar_chart(d[['z_flag','iqr_flag','ml_flag']].sum()); st.dataframe(d[d.risk_votes>0]); st.download_button('Download results',d.to_csv(index=False),'anomalies.csv')
