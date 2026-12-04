---
title: "LINQ กับ foreach ให้ผลเหมือนกัน"
category: data
tags: ["linq", "foreach", "Where"]
aliases: ["loop", "วนลูป", "while", "cursor", "fetch", "ลิงค์"]
languages: ["csharp"]
source_rows: ["2.44"]
---

# LINQ กับ foreach ให้ผลเหมือนกัน

```csharp
C = gvTransition.Rows.ToList().Where(a => Convert.ToString(a.Cells["ITAsset_Select"].Value).Equals(Convert.ToString(gvTransition.CurrentRow.Cells["ITAsset_Select"].Value))).Count();

foreach (GridViewRowInfo rowInfo in gvTransition.Rows)
{
     string  ITAsset_Select_Temp = Convert.ToString(rowInfo.Cells["ITAsset_Select"].Value);
     if (Temp.Equals(ITAsset_Select_Temp))
     {
         C += 1;
     }
}
```
