# Day 11 — End-to-End Power BI Project

## Learning objectives
Complete a business reporting project, validate it and explain it honestly in interviews.

## Start with the business requirement
FreshMart (fictional supermarket) wants a reusable report to monitor three branches. A junior analyst should understand the need before opening Power BI.

Development lifecycle: business questions → understand data → clean and prepare → data model → decide KPIs/charts/pages → DAX → build and validate report → publish and confirm with stakeholder → maintenance. Revisit earlier steps when requirements change.

### Compact BRD (Business Requirements Document)
Objective: monitor sales and gross profitability. Users: authorised managers and owners. Sources: Sales, Product, Store, Calendar. KPIs: Total Sales, Total Cost, Gross Profit, Gross Profit %, Total Quantity, Sales Transactions. Pages: Sales Overview and Detailed Analysis. Filters: Branch, Product, Date. Desired refresh: daily subject to source availability. Acceptance: correct results, working filters and stakeholder approval. BRD format varies by organisation.

Our model has ten valid Sales records, three Product rows, three Store rows, 365 Calendar dates and three active single-direction 1:* relationships. Reuse Day 10 report and Day 6–9 measures. Plan a clean overview page and a detailed page with matrix, cost and profit details. Do not rebuild unnecessarily.

### Validation and maintenance
Compare like-for-like source totals, period and filters. Duplicate S005 can overstate sales by ₹2,000. Without Store relationship, ₹23,000 may repeat against three branches; summing those displayed rows incorrectly gives ₹69,000, even if grand total is ₹23,000. Bengaluru filter shows ₹11,000, not an overall error. Investigate before correcting.

Developer testing → business UAT (User Acceptance Testing) → feedback/corrections → approval and release → monitor refresh and changes. Publish only with permission. Maintain accurate definitions and document limitations.

## Interview project explanation
As part of my Power BI training, I developed a supermarket sales analytics project to monitor branch and product performance. I imported CSV files, applied business cleaning rules in Power Query, built a Star Schema and used DAX for sales, cost, gross profit and YTD. I developed interactive charts and slicers, reconciled source values and tested filters. Explain in your own words; never claim classroom experience as real employment.

## Practical exercise

Review BRD and Day 10 report. Verify model and measures; complete Sales Overview and Detailed Analysis (matrix with branch/product and cost/profit). Add date filtering for the reporting period. Validate filters and overall ₹23,000 sales, ₹16,100 cost, ₹6,900 profit, 30% margin, 72 units, 10 sales records, 3 products, YTD ₹23,000 through 5 Nov. Prepare three observations: Bengaluru 47.8% of sales, Rice 56.5%, gross margin 30% under standard cost assumptions. Do not infer causes without evidence. Save PBIX for Day 12.

## Interview preparation

**What are the project steps?**

Requirements, data understanding, preparation, modelling, KPI design, DAX, report/validation, publish, maintenance.

**What is a BRD?**

Document of business objectives, KPIs and deliverables.

**How validate a report?**

Compare verified source values and check models, measures and filters.

**What if values do not match?**

Check comparable scope, duplicates, missing data, relationships and logic.

**What is UAT?**

Business users confirm that requirements are met.

**What follows development?**

Review, approval, publish, refresh and maintenance.
