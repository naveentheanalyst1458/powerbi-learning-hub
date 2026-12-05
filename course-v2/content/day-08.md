# Day 8 — DAX SUM and SUMX

## Learning objectives
Understand aggregation, iteration and row-by-row revenue calculations.

If Sales Amount is already available, use SUM. If quantity and price are separate, multiply corresponding values for every transaction and then add the results.

```dax
Total Sales = SUM(Sales[Sales Amount])
Total Sales SUMX = SUMX(Sales, Sales[Quantity] * Sales[Unit Price])
```

SUM accepts one numeric column. SUMX accepts a table and expression. It evaluates the expression for each relevant row and sums numeric results; no additional stored column is required.

| Product | Quantity | Price | Result |
|---|---:|---:|---:|
| Rice | 10 | ₹500 | ₹5,000 |
| Milk | 15 | ₹200 | ₹3,000 |
| Fruits | 8 | ₹250 | ₹2,000 |
| Total | 33 | | ₹10,000 |

### Common mistake

```dax
Wrong Sales = SUM(Sales[Quantity]) * SUM(Sales[Unit Price])
```

This gives 33 × 950 = ₹31,350 in the example, overstating actual sales by ₹21,350. It multiplies unrelated aggregate values, not corresponding row values. Valid syntax does not guarantee business correctness.

Both SUM and SUMX measures can respond to slicers. Neither is universally faster or better. Use the simpler function that meets the requirement.

## Practical exercise

Create Total Sales SUMX, compare with existing Total Sales and test the Branch slicer. Both measures must return Bengaluru 11000, Mysuru 7000, Hassan 5000, overall 23000. Once verified, change the original Total Sales measure to the SUMX formula. If nothing else depends on Sales Amount, remove that column; remove the redundant comparison measure if not needed. Save PBIX. This is a model storage simplification, not a proven performance improvement.

## Interview preparation

**SUM vs SUMX?**

SUM adds a column; SUMX evaluates and adds row expressions.

**Why iterator?**

SUMX evaluates the expression across rows.

**Can SUM multiply two columns directly?**

No. It accepts a column reference.

**Can SUM and SUMX agree?**

Yes, when adding the same row-level amounts.

**Which is better?**

Depends on the calculation and model.

**How can SUMX reduce stored columns?**

Calculate and aggregate within a measure.
