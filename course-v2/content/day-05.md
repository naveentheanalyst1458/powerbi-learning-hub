# Day 5 — Data Modelling Practical

## Learning objectives
Understand relationship types, Star/Snowflake schemas, cross-filter direction and a basic calendar.

| Cardinality | Example |
|---|---|
| 1:1 | Employee and contact tables both have unique Employee IDs |
| 1:* | Product contains unique keys, Sales repeats them |
| *:1 | Same One-to-Many relationship viewed from the other side |
| *:* | Multiple products can be associated with multiple promotions |

For many-to-many business associations a mapping table can represent product/promotion pairs. We only introduce this concept. Cardinality depends on the relationship column's uniqueness, not entire-row duplication.

A schema is the arrangement of tables and relationships. Star Schema connects dimensions directly to a fact table. Snowflake Schema has some dimensions split into related sub-dimensions (Category → Product → Sales). Star is generally simpler for Power BI. Neither is universally better.

Cross-filter direction determines filter propagation. Single direction normally filters from dimension to fact; Both can introduce ambiguity and complexity. Use Single for our Star Schema.

A Calendar dimension provides a consistent date range for filtering and time-based calculations. Our CSV covers all 365 dates of 2026.

## Remember
Use direct dimension-to-fact relationships and validate them.

## Practical exercise

Import Supermarket_Stores.csv as Store and Supermarket_Date.csv as Calendar. Confirm Branch is Text and both Date columns are Date. Verify active single-direction One-to-Many relationships: Product[Product] → Sales[Product], Store[Branch] → Sales[Branch], Calendar[Date] → Sales[Sale Date]. Mark Calendar as the date table using its Date column. Sort Calendar[Month] by Month_Number if displaying month names. Validate Store[Branch] with Sum of Sales[Quantity]: Bengaluru 35, Mysuru 22, Hassan 15; total 72. Save PBIX. Expected model: four tables, three relationships.

## Interview preparation

**What are the relationship types?**

One-to-One, One-to-Many (or Many-to-One), Many-to-Many.

**What is Star Schema?**

Dimensions directly connect to a central fact.

**What is Snowflake?**

Some dimensions connect through sub-dimensions.

**Why prefer Star?**

Simpler filter paths and analysis.

**What is cross-filter direction?**

Direction in which filters propagate.

**Why a Date table?**

Consistent filtering/grouping and time-based calculations.
