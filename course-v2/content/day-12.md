# Day 12 — Power BI Service

## Learning objectives
Understand workspaces, semantic models, publishing, dashboards, sharing, scheduled refresh, gateway and basic access control.

Desktop typically develops reports. [Power BI Service](https://app.powerbi.com/) is the online platform for centrally publishing, viewing and managing reports and dashboards. Authorised work/school account, permissions and licensing are required for live practice; no paid subscription is compulsory for our course.

A Workspace organises content. My Workspace is personal; shared workspaces support collaboration under appropriate licensing. Publishing our imported PBIX usually creates a report (pages, visuals, filters) and semantic model (tables, imported data, relationships and measures; previously called dataset). Several reports may reuse a model.

| Report | Dashboard |
|---|---|
| Multiple interactive pages possible | Single canvas in Service |
| Uses semantic model | Tiles may come from multiple reports/models |
| Slicers and detailed exploration | At-a-glance monitoring |

Dashboard tiles may open underlying reports. A dashboard is not the same as a report page.

### Sharing and licensing
Workspace roles: Admin manages workspace/access; Member collaborates and distributes; Contributor creates/edits; Viewer consumes. Use least privilege; report-specific sharing may be preferable to workspace access. Free supports individual use; Pro supports sharing/collaboration; PPU provides premium per-user capabilities. Eligible capacity (e.g. Fabric F64+) can support authorised free viewers. Actual requirements depend on capacity, license, permissions and tenant settings. Publish to Web makes content public and is not secure sharing. Never publish confidential data this way.

### Refresh and gateway
Imported data can be refreshed without republishing the PBIX every time. Semantic Model settings: configure connection, credentials, gateway if needed, schedule/time zone. Check refresh history. Local CSV sources generally need a running configured on-premises gateway for cloud refresh. Supported cloud sources may refresh without that gateway. Troubleshoot credentials, source path, gateway state and schema changes.

### Row-Level Security (RLS)
RLS restricts authorised rows, unlike slicers used for analysis. Business owner sees all ₹23,000; Bengaluru manager sees ₹11,000, Mysuru ₹7,000, Hassan ₹5,000 in a simulated design. Define, assign and test roles. RLS does not restrict workspace Admin/Member/Contributor in the same way as Viewer. Gateway installation and advanced security implementation are out of scope.

## Practical exercise

Choose live or simulation. Live: open PBIX → Home Publish → authorised sign-in → authorised workspace → validate report and semantic model → optionally pin key visuals to a dashboard if permitted → review refresh/access settings. Use [official publish instructions](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-upload-desktop-files). Simulation: select workspace, simulate publish, identify report/model, pin Sales and Profit tiles, explain roles/gateway, investigate one simulated refresh failure and test RLS examples. No real accounts or workspaces are created by simulation.

## Interview preparation

**What is Service?**

Online publishing, viewing and management platform.

**What is a Workspace?**

Environment for organising Power BI content.

**What is a Semantic Model?**

Underlying tables, relationships, calculations and data connections.

**Report vs Dashboard?**

Interactive pages vs one tile canvas in Service.

**What is Scheduled Refresh?**

Updates imported model data at configured intervals.

**What is a gateway?**

Secure connection from supported on-premises sources to cloud services.

**What is RLS?**

Restricts rows of data accessible to users.

**What are workspace roles?**

Admin, Member, Contributor, Viewer.

**What if refresh fails?**

Check history, source, credentials, gateway and schema.
