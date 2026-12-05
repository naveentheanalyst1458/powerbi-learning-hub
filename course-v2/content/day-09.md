# Day 9 — Business Calculations Using DAX

## Learning objectives
Calculate sales, cost, gross profit, margin, basic filter context and YTD.

Sales alone does not tell us whether the supermarket is profitable. Quantity is in Sales; standard unit cost is in Product. RELATED retrieves a matching cost through the existing relationship. Assume constant standard unit costs (Rice 350, Milk 140, Fruits 175); actual accounting may require historical costs and further rules.

```dax
Total Sales = SUMX(Sales, Sales[Quantity] * Sales[Unit Price])
Total Cost = SUMX(Sales, Sales[Quantity] * RELATED('Product'[Standard_Unit_Cost]))
Gross Profit = [Total Sales] - [Total Cost]
Gross Profit % = DIVIDE([Gross Profit], [Total Sales])
```

Create separately; format Gross Profit % as Percentage without multiplying the DAX result by 100. DIVIDE returns BLANK by default for zero/blank denominators. Gross profit excludes other operating expenses, so it is not net profit. Reuse base measures to keep calculations maintainable.

Filter context determines which data is considered in a calculation. Slicers, visual categories, filters, relationships and DAX can change it. Row context identifies the current row (calculated columns, iterators). CALCULATE evaluates in modified filter context.

```dax
Rice Sales = CALCULATE([Total Sales], 'Product'[Product] = "Rice")
Sales YTD = TOTALYTD([Total Sales], 'Calendar'[Date])
```

Rice Sales sets the Product filter to Rice and retains other applicable filters. Overall result ₹13,000. Monthly Sales is Total Sales grouped by calendar month and year. YTD accumulates from the start of the year to the relevant date. Illustrative monthly example: Jan 10000, Feb 15000, Mar 12000, Apr 18000, May 20000; March YTD 37000, May YTD 75000. Our actual data covers only November 2026. Use the marked Calendar table; fiscal years may have different boundaries.

| Branch | Sales | Cost | Profit | Margin |
|---|---:|---:|---:|---:|
| Bengaluru | 11000 | 7700 | 3300 | 30% |
| Mysuru | 7000 | 4900 | 2100 | 30% |
| Hassan | 5000 | 3500 | 1500 | 30% |
| Total | 23000 | 16100 | 6900 | 30% |

## Practical exercise

Create Total Cost, Gross Profit, Gross Profit %, Rice Sales and Sales YTD in the existing PBIX. Reuse Total Sales. Validate branch table above. Create Calendar[Date] table visual with Total Sales and Sales YTD for 1–5 Nov. Expected daily 8000, 6000, 3000, 4000, 2000; YTD 8000, 14000, 17000, 21000, 23000. Save.

## Interview preparation

**How calculate profit?**

Sales minus cost; gross profit if cost is product cost.

**How calculate margin?**

DIVIDE profit by sales; format as percent.

**Why DIVIDE?**

Handles zero/blank denominator safely.

**What is RELATED?**

Retrieve a value through a suitable relationship.

**What is filter context?**

The data considered by an expression.

**What is CALCULATE?**

Evaluates in modified filter context.

**What is YTD?**

Accumulated value from start of year through reporting date.
