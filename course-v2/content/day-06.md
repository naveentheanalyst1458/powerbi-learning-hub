# Day 6 — Introduction to DAX

## Learning objectives
Understand DAX and choose between measures, calculated columns and calculated tables.

## Why DAX?
Our manager needs sales, quantity and profit, but the raw data has quantity and unit price. DAX (Data Analysis Expressions) is a formula language for model calculations. Create a formula once and reuse it.

### Calculated column
Creates a value for each row, stored in our imported model. Select Sales → New column.

```dax
Sales Amount = Sales[Quantity] * Sales[Unit Price]
```

Rice: 10 × 500 = ₹5,000; Milk: 15 × 200 = ₹3,000; Fruits: 8 × 250 = ₹2,000. Use columns when you need row-level information or categories.

### Measure
Select Sales → New measure.

```dax
Total Sales = SUM(Sales[Sales Amount])
Total Quantity = SUM(Sales[Quantity])
```

Create each measure separately. A measure evaluates as required in the current context; the same formula gives ₹11,000 for Bengaluru and ₹23,000 for all branches. Individual measure results are not stored as additional model data.

### Calculated table
Modeling → New table.

```dax
Bulk Sales = FILTER(Sales, Sales[Quantity] >= 10)
```

Creates a model table from an expression. It is stored and recalculated during applicable refreshes, not rebuilt by report slicers. It is different from a virtual table expression used within a measure.

| Feature | Measure | Calculated Column | Calculated Table |
|---|---|---|---|
| Output | Result | New field | New table |
| Stored results | No | Yes | Yes |
| Responds dynamically to slicer | Usually | No | No |
| Example | Total Sales | Sales Amount | Bulk Sales |

Additional stored columns/tables can increase model size and refresh time. Use measures for aggregated results when suitable, columns for row attributes, and tables when an additional model table is required.

## Practical exercise

Create Sales Amount column and Total Sales/Total Quantity measures. Add cards and Store[Branch] slicer. Validate ₹23,000 and 72 units overall; Bengaluru ₹11,000/35, Mysuru ₹7,000/22, Hassan ₹5,000/15. Create Bulk Sales table and verify S001, S002, S005, then delete the demonstration table. Save PBIX.

## Interview preparation

**What is DAX?**

Data Analysis Expressions, the model calculation language.

**Why DAX?**

Custom reusable business calculations.

**What is a measure?**

Calculation evaluated as required, generally responding to context.

**What is a calculated column?**

Stored row-level expression result in an imported table.

**Measure vs column?**

Dynamic result vs stored row values.

**What is a calculated table?**

New model table defined by a DAX expression.

**Disadvantages of calculated columns?**

Possible increase in model size and refresh time.
