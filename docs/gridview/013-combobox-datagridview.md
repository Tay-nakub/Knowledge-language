---
title: "สร้างรายการ ComboBox ใน DataGridView"
category: gridview
tags: ["ComboBoxColumn", "combobox"]
aliases: ["grid view", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "compobox", "dropdown", "ddl", "dropdownlist", "raddropdown", "ดรอปดาวน์"]
languages: ["csharp"]
source_rows: ["0.16"]
---

# สร้างรายการ ComboBox ใน DataGridView

```csharp
try
{
    DataGridViewComboBoxColumn ComCol = (DataGridViewComboBoxColumn)DgvRequestType;
    List<string> TTTT = new List<string>();
    TTTT.AddRange(new string[] { "Maintence/ปัญหา", "New Order/สั่งซื้อสินค้า", "Instrall Program","เบิกอุปกรณ์","Borrow","Programming & Design","Other" });//การสร้างรายการใน combobox ใน datagridview
    ComCol.DataSource = TTTT;
}
catch { }
```
