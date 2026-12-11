# Applied AI and Data Analytics Portfolio
Four projects in one Streamlit application. Install Python 3.11+, then `pip install -r requirements.txt` and `streamlit run app.py`.

- Copilot: approved question-to-SQL mapping, isolated in-memory DuckDB with external access disabled, quality checks, optional OpenAI/Gemini explanations and deterministic fallback. No arbitrary generated SQL is executed. Set API keys through environment variables OPENAI_API_KEY or GEMINI_API_KEY; never commit credentials. Aggregate results may be sent to the chosen provider. AI explanations are not independently fact-checked.
- Economic forecasting: synthetic monthly indicators, training-only standardized equal-weight risk index, Pearson test, Holt trend forecast, chronological holdout and naive comparison. Correlation p-values are illustrative and do not adjust for time dependence. Not actual economic forecasts.
- Credit risk: synthetic applicants, debt ratio feature, logistic baseline, Optuna random forest tuning on training folds, untouched holdout and training-fold stability across seeds. Feature importance is not causal or individual explanation. Not suitable for lending decisions.
- Anomalies: synthetic sales, injected anomalies, Z-score, IQR and Isolation Forest comparison, vote-based risk indicator and CSV export. Flags require human review.

## Verification
See test_results.txt for actual local runs of forecasting, credit and anomaly modules. Python syntax checked. DuckDB, Streamlit and external API integrations were not executed in the build environment. No live deployment. Data is synthetic throughout; no claims of real business impact. Power BI/Excel and SHAP are not included. For deployment, push to a GitHub repository and select app.py in Streamlit Community Cloud.
