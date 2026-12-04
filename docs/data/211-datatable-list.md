---
title: "ลบรายการใน DataTable ด้วย List"
category: data
tags: ["DataTable", "delete", "List"]
aliases: ["remove", "truncate", "data table", "datable"]
languages: ["csharp"]
source_rows: ["3.55"]
---

# ลบรายการใน DataTable ด้วย List

Datatable ลบรายการใน datatable
ใช้ List

```csharp
List<DataRow> temp = new List<DataRow>();
foreach (DataRow dr in MSClass.tb_TemplateHDExpression.Rows)
{
if (MSClass.TInt(dr["Seq"]).Equals(Row))
{
    temp.Add(dr);
}
}
foreach (DataRow dr in temp)
{
dr.Delete();
}
```
