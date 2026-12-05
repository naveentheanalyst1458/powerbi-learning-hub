# Day 2 — Power Query Basics

## Learning objectives
Understand ETL, data sources, the meaning of a row, and Power Query Editor.

## Why prepare data?
Branch files can contain inconsistent product names, date formats, missing values and duplicates. Before creating a report, understand what the data means and whether it can be trusted. Power Query is a preparation and transformation tool. It records steps that can be applied again to updated source data.

ETL means Extract (retrieve source data), Transform (clean and organise it), Load (put it into the destination, here an imported Power BI model).

A row in our Sales table is a sales record; columns describe sale ID, date, branch, product, quantity and unit price. Ask what each row represents, which fields are necessary, and whether values are complete and accurate.

## Connect and inspect
Home → Get data supports Excel, Text/CSV, SQL Server, Folder, Web and SharePoint connectors. We use CSV and Excel first. Load imports using current/default query settings; Transform Data opens the editor for inspection and cleaning.

The editor has a ribbon (commands), Queries pane (available queries), data preview (sample records) and Query Settings (properties and Applied Steps). Source → Removed Columns → Renamed Columns → Replaced Value illustrates recorded operations. Selecting a step previews its result. Standard transformations do not edit the original source file.

Close & Apply applies changes and loads enabled queries into the model. M is the Power Query formula language; the interface generates expressions for us. Advanced M is out of scope.

## Remember
Understand the source first; inspect types and steps before applying.

## Practical exercise

Download the raw CSV. Open Power BI Desktop → Home → Get data → Text/CSV → choose the file → Transform Data. Explore the four editor areas and inspect Applied Steps and detected types. Today only inspect; retain any errors for Day 3 instead of deleting records. Close & Apply if possible; save Supermarket_Analytics.pbix. Keep the original CSV unchanged. If automatic type conversion prevents loading, remove that conversion step and apply the query with raw text values.

## Interview preparation

**What is Power Query?**

A data preparation and transformation tool.

**What is ETL?**

Extract, Transform, Load.

**Load vs Transform Data?**

Load imports using current settings; Transform Data opens the editor.

**What are Applied Steps?**

Recorded query operations repeated during refresh.

**Does Power Query change the source?**

Standard transformations change the query result, not the original file.

**What is M?**

The formula language used by Power Query.
