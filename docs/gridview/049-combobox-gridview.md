---
title: "ใส่รายการเข้า ComboBox ที่อยู่ใน GridView"
category: gridview
tags: ["ComboBoxColumn", "array"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "compobox", "dropdown", "ddl", "dropdownlist", "raddropdown", "ดรอปดาวน์"]
languages: ["csharp"]
source_rows: ["2.3"]
---

# ใส่รายการเข้า ComboBox ที่อยู่ใน GridView

การเอาไปใส่ใน  CompoBox ที่มีอยู่แล้ว  gridview

```csharp
string[] AA = new String[] { "Mobile", "Business", "Fax" };
GridViewComboBoxColumn Comcol = (GridViewComboBoxColumn)gvNewOrder.Columns["Type"];
Comcol.DataSource = AA;
```
