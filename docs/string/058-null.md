---
title: "ดัก null ให้คืนค่าว่าง"
category: string
tags: ["null", "TryString"]
aliases: ["empty", "isnull"]
languages: ["csharp"]
source_rows: ["2.12"]
---

# ดัก null ให้คืนค่าว่าง

```csharp
if (TryString(dgvHistory.Rows[e.RowIndex].Cells[e.ColumnIndex].Value).Equals(""))
return;

private string TryString(object Val)
{
try
{
if (Val == null)
return "";
else
return Convert.ToString(Val);
}
catch { return ""; }
}
```
