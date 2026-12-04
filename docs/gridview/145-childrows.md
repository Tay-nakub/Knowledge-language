---
title: "วน ChildRows เอาเฉพาะแถวที่แสดงอยู่"
category: gridview
tags: ["ChildRows", "filter"]
aliases: ["ฟิวเตอร์", "กรอง", "search", "ค้นหา", "find", "บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["2.109"]
---

# วน ChildRows เอาเฉพาะแถวที่แสดงอยู่

เอาเฉพาะตัวที่โชว์

```csharp
foreach (GridViewRowInfo rd in  dgvEQU.ChildRows)
{
    decimal.TryParse(Convert.ToString(rd.Cells["dgvAsstCost"].Value), out Total);
    TotalAmount = TotalAmount + Total;
}
```
