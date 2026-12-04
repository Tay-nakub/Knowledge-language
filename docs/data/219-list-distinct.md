---
title: "List และ Distinct"
category: data
tags: ["List", "distinct"]
aliases: ["duplicate", "ซ้ำ"]
languages: ["csharp"]
source_rows: ["3.63"]
---

# List และ Distinct

```csharp
Foreach distinct
```

```csharp
var ls = new List<string>();
foreach (var dr in dgvDL.Rows.Select(o => dbclass.TSt(o.Cells["dgvItemNo"].Value)).Distinct())
{
    ls.Add(dbclass.TSt(dr));
}
```
