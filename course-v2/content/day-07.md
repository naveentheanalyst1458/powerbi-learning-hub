# Day 7 — DAX Count Functions

## Learning objectives
Choose the appropriate count function and understand blanks, repeated values and Boolean support.

Use a separate Count Practice table, not our main project, because Sales has no customer IDs or membership field.

| Sale ID | Customer ID | Quantity | Member |
|---|---|---:|---|
| S001 | C101 | 10 | True |
| S002 | C102 | 5 | False |
| S003 | C101 | 8 | True |
| S004 | C103 | 3 | True |
| S005 | Blank | 2 | False |
| S006 | C102 | Blank | Blank |

A customer visiting five times is one known customer but five transactions. Choose the function based on what the business wants to count.

```dax
Quantity Count = COUNT('Count Practice'[Quantity])
Membership Records = COUNTA('Count Practice'[Member])
Bulk Transaction Count = COUNTX('Count Practice', IF('Count Practice'[Quantity] >= 5, 1, BLANK()))
Total Transactions = COUNTROWS('Count Practice')
Distinct Customer IDs = DISTINCTCOUNT('Count Practice'[Customer ID])
Unique Known Customers = DISTINCTCOUNTNOBLANK('Count Practice'[Customer ID])
```

Create each measure separately.

| Function | What it counts | Result |
|---|---|---:|
| COUNT | Non-blank numbers, text, dates; Boolean unsupported | 5 |
| COUNTA | Non-blank values including True and False | 5 |
| COUNTX | Supported non-blank results of a row expression | 3 |
| COUNTROWS | Table records | 6 |
| DISTINCTCOUNT | Distinct IDs including BLANK | 4 |
| DISTINCTCOUNTNOBLANK | Distinct IDs excluding BLANK | 3 |

COUNTX is an iterator. In the example, IF returns 1 for Quantity ≥ 5 and BLANK otherwise. COUNTX counts only qualifying results. COUNT supports text and dates, unlike Excel COUNT. False is a value, not a blank. Distinct customer totals cannot generally be obtained by adding branch-level distinct counts because customers may overlap. Use COUNTROWS for counting records.

## Practical exercise

In a separate PBIX, Enter data using the six rows above. Missing cells must be empty, not the text Blank. Set types: IDs Text, Quantity Whole Number, Member True/False. Create the six measures and verify results 5, 5, 3, 6, 4, 3. If all membership values import as text, explicitly set Boolean type before testing.

In the main PBIX add these three measures separately:

```dax
Sales Transactions = COUNTROWS(Sales)
Products Sold = DISTINCTCOUNTNOBLANK(Sales[Product])
Active Branches = DISTINCTCOUNTNOBLANK(Sales[Branch])
```

Expected 10, 3, 3. Save.

## Interview preparation

**COUNT vs COUNTA?**

COUNTA supports Boolean values; both skip blanks.

**COUNT vs COUNTROWS?**

COUNT counts supported non-blank column values; COUNTROWS counts table records.

**What is COUNTX?**

Evaluates an expression for each row and counts supported non-blank results.

**Does DISTINCTCOUNT include blank?**

Yes, as one distinct value.

**Count unique known customers?**

DISTINCTCOUNTNOBLANK on Customer ID.

**Can we sum branch distinct counts?**

Not necessarily; customers may overlap.
