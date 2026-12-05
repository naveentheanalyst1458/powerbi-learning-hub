# Day 3 — Data Cleaning Using Power Query

## Learning objectives
Identify data quality problems, transform data and validate the result.

## Business problem
Duplicate sales or missing prices can make a beautiful report misleading. Never remove records blindly. Our 13-row source has one exact duplicate (S005), a missing unit price (S011), and invalid quantity Error (S012). Bangalore/Bengaluru represent the same branch; Mysuru has surrounding spaces; milk has inconsistent case. 03/11/2026 means 3 November for this exercise.

| Operation | Purpose |
|---|---|
| Remove Columns | Drop Source_Note after confirming no reporting need |
| Rename | Sale_ID → Sale ID, Sale_Date → Sale Date, Unit_Price → Unit Price |
| Trim | Remove surrounding spaces in Branch |
| Replace Values | Bangalore → Bengaluru |
| Capitalize Each Word | Standardise Product names |
| Change Type | Text IDs/names; whole number Quantity; decimal Unit Price; Date for Sale Date |

Remove automatic Changed Type if it interferes with cleaning. Standardise the inconsistent date while it is text, then convert to Date. Using Locale is useful for regional formats. IDs are often text even when numeric-looking.

A null is a missing value; an error is a failed operation. Missing price does not mean zero price. Investigate with the business first. Our classroom rule excludes S011 and S012 from valid reporting data, retains the raw file and records the reason. Remove exact duplicates only after establishing that the repeat is unintended. Same price/product does not make two separate transactions duplicates.

Power Query depends on source availability, stable columns, formats and clear business rules. A moved file, renamed column or unexpected type can cause refresh failures.

## Remember
Clean to match agreed business rules, then reconcile records and totals.

## Practical exercise

Open Day 2 PBIX → Transform data. Remove premature Changed Type; select all seven source columns and Remove Duplicates; remove Source_Note; rename three columns; trim Branch and replace Bangalore; capitalise Product; replace 03/11/2026 with 2026-11-03 before Date conversion; set types; filter missing Unit Price and remove Quantity conversion error. Record exceptions separately. Close & Apply and save. Expected: 13 → 12 after duplicate → 11 after missing price → 10 after error; six columns. Valid sales Bengaluru ₹11,000, Mysuru ₹7,000, Hassan ₹5,000, total ₹23,000. Do not alter the raw file.

## Interview preparation

**How do you handle nulls?**

Investigate why values are missing; apply agreed business rules.

**Null vs error?**

Null is missing; error is a failed operation.

**How do you remove duplicates?**

Verify the grain and key, then remove confirmed duplicate records.

**Why are data types important?**

They determine interpretation, calculations and date analysis.

**Trim vs Clean?**

Trim removes surrounding whitespace; Clean removes non-printable control characters.

**What if a source column is renamed?**

Referencing steps may fail; review the source or query.
