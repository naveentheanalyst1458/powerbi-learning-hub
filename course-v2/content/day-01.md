# Day 1 — Introduction to Power BI

## Learning objectives
Understand BI, Power BI, users and uses, components, Desktop vs Service and the interface.

## From data to decisions
Imagine a supermarket with ten branches and thousands of billing records. The owner wants to know which branch is performing well, which products sell most and whether the business is profitable. Individual rows cannot answer these questions easily. Business Intelligence (BI) is the process of organising, analysing and presenting data to support decisions. Power BI is Microsoft's BI platform: connect, clean, analyse and visualise data.

Sales teams compare revenue and targets; Finance reviews expenses and profit; HR analyses employee counts and attrition; Operations tracks quality and delivery; Inventory monitors stock. Analysts prepare models and reports, business users explore them, and administrators manage access and settings. Power BI can reuse saved transformation steps and calculations instead of repeating manual reporting every month. No programming knowledge is needed to start; DAX formulas come later.

## How the components work together
Data sources → Power Query (prepare) → data model (relationships and DAX) → Report View (visualise) → Power BI Service (publish and manage). DAX is part of the model, not a separate data store.

| Desktop | Service |
|---|---|
| Windows application, free to install | Cloud platform, free and paid options |
| Typically build reports and models | Typically publish, share and manage reports |
| Local PBIX files | Online workspaces and content |

Both environments support some authoring. Sharing requires suitable permissions and licensing. Service details are covered on Day 12.

## Installation and interface
Install Power BI Desktop via [Microsoft's official instructions](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop), ideally before class. Explore the ribbon, report canvas, panes and pages. Table View inspects model rows; Model View manages relationships; Report View creates visuals; Home → Transform data opens Power Query Editor.

## Remember
BI is a process; Power BI is a tool. Start with a business question, not a chart.

## Practical exercise

Trainer demonstrates the interface and a small interactive report. In a separate illustrative monthly example, Bengaluru sells ₹3.5 lakh (cost ₹2.8 lakh, target ₹3 lakh), Mysuru ₹2.5 lakh (cost ₹2 lakh, target ₹3 lakh), Hassan ₹1.5 lakh (cost ₹1.2 lakh, target ₹2 lakh). Select branches and observe sales, profit and target achievement. Overall sales ₹7.5 lakh; profit ₹1.5 lakh; target ₹8 lakh; Bengaluru exceeds target by ₹50,000; Mysuru and Hassan miss it. This is not the transaction dataset used from Day 2. Detailed report building is Day 10.

## Interview preparation

**What is BI?**

Organise, analyse and present data to support business decisions.

**What is Power BI?**

A Microsoft BI platform for connecting, preparing, analysing and visualising data.

**Why do businesses use it?**

To monitor performance, reduce repetitive reporting and support decisions.

**What are its main working components?**

Power Query, model, DAX, Report View and Service.

**Desktop vs Service?**

Desktop typically builds reports; Service publishes, shares and manages them.

**What is the development workflow?**

Requirements, data, cleaning, modelling, calculations, visuals, validation, publishing.
