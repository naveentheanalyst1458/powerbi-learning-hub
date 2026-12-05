# Day 4 — Data Modelling Basics

## Learning objectives
Understand table grain, Fact and Dimension tables, keys, cardinality and relationships.

## Why several tables?
Sales records contain quantity and selling price. Product master data describes categories and standard costs; Store master describes locations. A data model organises related tables so we can analyse sales using these descriptive fields without combining everything into one table.

Fact tables contain business events and measurements; dimensions describe things we filter and group by. One sales record is the grain of our Sales table. The role of a table depends on its business purpose, not whether whole rows are duplicated.

| Fact | Dimension |
|---|---|
| Business events/measures | Descriptions and categories |
| Often repeated foreign keys | Unique relationship key |
| Sales transactions | Product master |

A primary key uniquely identifies a record; a foreign key references another table's key. A product ID can appear many times in Sales, but is unique in Product. Power BI relationships use matching column values and compatible types. Cardinality describes key uniqueness (1 or *). One product to multiple sales is One-to-Many. Filters normally flow from Product to Sales in a single-direction relationship.

## Remember
Model according to business grain and key uniqueness, not duplicate rows alone.

## Practical exercise

Import Supermarket_Products.csv as Product. It contains Rice/Grocery/350, Milk/Dairy/140, Fruits/Fresh Produce/175 (standard cost). In Model View create or verify Product[Product] (1) → Sales[Product] (*) with Single direction and Active relationship. Product names are unique in this small dataset; stable IDs are generally preferable in real projects. Create a table visual with Product[Category] and Sum of Sales[Quantity]. Expected Grocery 26, Dairy 30, Fresh Produce 16; total 72. Save PBIX.

## Interview preparation

**What is data modelling?**

Organising tables and relationships for accurate analysis.

**Fact vs Dimension?**

Facts describe events/measurements; dimensions describe attributes used for grouping and filtering.

**What is a primary key?**

A unique record identifier.

**What is a foreign key?**

A reference to another table’s key.

**What is cardinality?**

Uniqueness of the relationship columns on each side.

**Explain One-to-Many.**

One product can occur in many sales transactions.

**What if a relationship is missing?**

Filters may not propagate, causing repeated or misleading results.
