# Pulse | Service finance analytics
Independent portfolio by Varun Tiwari. All figures are synthetic. Download dist/index.html and open in a modern browser. No dependencies or network calls. Run `node test.cjs` from this folder with Node 20+.

## Review walkthrough
1. Compare 2026 operating profit (₹51,907,469) with plan. Choose South and Q3 to narrow the table. The line chart retains the full year for context.
2. Change both forecast growth rates to zero. Projected profit should equal the selected actuals. Growth applies independently to monthly sales and total costs, rounded to whole INR.
3. Inspect expense outliers. Accounts starting with 6 are fixed, 7 are SG&A. Positive expense variance is adverse. Positive profit variance is favorable.
4. Reset to All zones and Full year. Filter the 39 negative-contribution orders and compare parts, travel and direct labor. Direct labor represents contractors. Staff payroll sits in overhead.
5. Check opening workforce plus hires less exits against closing workforce. Monthly payroll uses closing headcount times ₹58,000. Data hub reconciles aggregate movements and payroll.
6. Draft a ₹10,000 facilities accrual, approve and post it. The isolated demo register prevents duplicate month-zone-account combinations. Single-user browser storage has no role separation, durable audit trail or ERP connection. Use fictional data only.

## Excel and Power BI
Export Orders, GL and Workforce from Data hub. In Excel, create a PivotTable with zone and month as rows and actual and budget as sums from GL. In Power BI import the three CSVs under their file names without extensions. Use shared month and zone lookup tables with unique values and one-to-many relationships to each fact table. Avoid directly joining facts. Sort months by calendar number. Use these measures individually.

```dax
Revenue = SUM(Orders[revenue])
Direct Cost = SUMX(Orders, Orders[parts] + Orders[labor] + Orders[travel])
Operating Profit = [Revenue] - [Direct Cost] - SUM(GL[actual])
Plan Profit = SUM(Orders[budgetRevenue]) - SUM(Orders[budgetCost]) - SUM(GL[budget])
Profit Variance = [Operating Profit] - [Plan Profit]
Operating Margin = DIVIDE([Operating Profit], [Revenue])
Payroll Check = SUM(Workforce[payroll]) - CALCULATE(SUM(GL[actual]), GL[nature] = "Payroll")
```

Use a monthly line chart for actual and plan, a zone matrix for variance, and a payroll check card. Do not add workforce payroll twice. Replacing Orders in the browser leaves the GL and workforce assumptions unchanged. Refresh external reports manually after replacing exported files.
