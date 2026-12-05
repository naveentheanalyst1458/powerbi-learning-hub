# Day 13 — Interview Preparation & Practical Assessment

## Learning objectives
Explain core concepts, troubleshoot common issues, develop a simple report independently and discuss a training project honestly.

## Revision
BI starts with the business problem. Power Query prepares; modelling connects; DAX calculates; reports communicate; Service publishes and maintains. Review each day's interview questions. For actual interviews, choose examples rather than memorised definitions.

### Scenario practice
1. Sales higher than source: verify period/filters; investigate duplicates, relationship issues and DAX; reconcile verified records.
2. Bengaluru slicer does not change cards: check active Store relationship, filter direction, visual interactions and DAX removing filters.
3. Quantity and Unit Price only: `Total Sales = SUMX(Sales, Sales[Quantity] * Sales[Unit Price])`.
4. Refresh failed: review history, source availability, credentials, gateway and source schema.
5. Branch manager sees only own branch: define, assign and test RLS; use suitable consumer permissions.

## Assessment: 45 minutes, 50 marks
Start a fresh PBIX. Same four supplied datasets; no live Service access required. Do the work independently. Trainer checks the actual PBIX, not just checklist completion.

| Section | Minutes | Marks |
|---|---:|---:|
| Data Preparation | 10 | 10 |
| Data Modelling | 8 | 10 |
| DAX Calculations | 10 | 15 |
| Report Development | 12 | 10 |
| Validation and Business Understanding | 5 | 5 |
| Total | 45 | 50 |

Assessment answer key is separate in `docs/assessment-answer-key.md`. Reveal it only after completion; for a formal test keep it trainer-only. Knowledge quiz: five questions, 80% pass. Practical pass threshold is not yet agreed. The 45-minute timing is proposed and not classroom-tested.

## Practical exercise

Import four CSVs and apply agreed cleaning rules, model three dimensions and Sales, configure active Single 1:* relationships. Create Total Sales, Total Cost, Gross Profit, Gross Profit %, Sales Transactions. Display five measures using Cards, branch/product sales charts, daily trend and Branch slicer. Keep the report readable. Reconcile totals with source, test the slicer, identify two observations and save FreshMart_Assessment.pbix. Trainer marks each category using the scorecard, then records strengths and areas to improve.

## Interview preparation

**How would you explain your training project?**

Explain objective, source data, cleaning, star schema, measures, visuals and validation; identify it as a training project.

**Why do report totals differ?**

Check scope, data quality, relationships, DAX and report filters.

**What is the difference between SUM and SUMX?**

Existing numeric column aggregation vs row expression iteration.

**What should you check if the slicer fails?**

Relationship, filter direction, interactions and DAX.

**How do you protect data by branch?**

Appropriate RLS roles, assignment and verification.

**What is successful project delivery?**

Accurate, useful and approved reporting with ongoing maintenance.
