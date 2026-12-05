# Day 10 — Data Visualisations

## Learning objectives
Select appropriate visuals, use filters/slicers and create an interactive sales report.

Start with a business question. Charts communicate information more clearly than thousands of rows.

| Visual | Use |
|---|---|
| Bar | Compare branches/categories |
| Column | Compare products |
| Line | Trends over time |
| Pie/Donut | Contribution to a total (few categories) |
| Card | Important number |
| KPI | Performance against a target, typically with a trend axis |
| Table | Flat row/column details |
| Matrix | Grouped rows, columns and subtotals |
| Slicer | Visible interactive filtering |

A Card is not the same as a KPI visual. Example target ₹25,000 versus actual ₹23,000 = 92% achievement; target is illustrative, not part of our actual project. Use cards for our measures. Table is flat; Matrix resembles a PivotTable.

Visual-level filters affect one visual; page-level filters affect a page; report-level filters affect all pages. Slicers are visible report visuals and normally filter relevant visuals on their page. Interactions can be configured. Choose readable titles, aligned visuals, consistent colours and number formats. Avoid clutter.

## Report layout
Important business numbers at top, charts below, slicers easy to find. Branch and Product from their dimensions; Date from Calendar. Use actual Date field instead of automatic hierarchy for daily trend.

## Practical exercise

Open PBIX. Create Cards for Total Sales, Gross Profit, Gross Profit %, Sales Transactions. Bar: Store[Branch] and Total Sales. Column: Product[Product] and Total Sales. Line: Calendar[Date] and Total Sales (1–5 Nov). Matrix rows Store[Branch], columns Product[Product], values Total Sales. Add Branch and Product slicers.

| Branch | Rice | Milk | Fruits | Total |
|---|---:|---:|---:|---:|
| Bengaluru | 6000 | 3000 | 2000 | 11000 |
| Mysuru | 4000 | 2000 | 1000 | 7000 |
| Hassan | 3000 | 1000 | 1000 | 5000 |
| Total | 13000 | 6000 | 4000 | 23000 |

Validate ₹23,000 sales, ₹6,900 gross profit, 30% margin, 10 transactions; Bengaluru + Rice = ₹6,000. Daily sales 8000, 6000, 3000, 4000, 2000. Days with no matching data may appear blank in Power BI; simulation can show zero only when labelled. Save PBIX.

## Interview preparation

**How choose visual?**

Based on business question: comparison, trend, contribution or detail.

**Table vs Matrix?**

Flat versus grouped rows and columns with hierarchies/subtotals.

**Card vs KPI?**

Important number versus performance against goal and trend.

**Filter levels?**

Visual, page, report.

**Filter vs slicer?**

Slicer provides a visible canvas control; Filters pane supports different levels.

**Good report?**

Accurate numbers, meaningful visuals, clean layout and useful interactions.
