---
title: "GridView กำหนดค่าสูงสุดของคอลัมน์ตัวเลข"
category: gridview
tags: ["decimal", "maximum", "column"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "culumns", "cullom"]
languages: ["csharp"]
source_rows: ["3.122"]
---

# GridView กำหนดค่าสูงสุดของคอลัมน์ตัวเลข

Maximum Decimal Column
กำหนดค่า max หรือค่ามากสุดในการกรอกข้อมูล

```csharp
// Get the decimal column
GridViewDecimalColumn decimalColumn = dgvData.Columns["OrderQty"] as GridViewDecimalColumn;

if (decimalColumn != null)
{
// Set the maximum decimal places
decimalColumn.DecimalPlaces = 0;

// Optionally, set the maximum number of digits
decimalColumn.Maximum = OrderQty; // Example: Maximum value of 100,000

// Optionally, set the minimum value
decimalColumn.Minimum = 0;
}
```
