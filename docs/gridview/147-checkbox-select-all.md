---
title: "Checkbox เลือกทั้งหมด (Select All)"
category: gridview
tags: ["checkbox", "select all"]
aliases: ["ดึงข้อมูล", "query", "คิวรี", "เช็คบ็อกซ์", "cball"]
languages: ["csharp"]
source_rows: ["2.111"]
---

# Checkbox เลือกทั้งหมด (Select All)

```csharp
try
{
    dgvListRequisition.EndEdit(); dgvListRequisition.ChildRows.ToList().Where(a => a.IsVisible)
        //.Where(a => Convert.ToBoolean(a.Cells["SLC"].Value))
                      .ToList()
                      .ForEach(a =>
                      {
                          a.Cells["Check"].Value = true;
                      }
    );
}
catch (Exception ex) { MessageBox.Show(ex.Message); }
```
