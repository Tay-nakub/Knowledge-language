---
title: "เพิ่มข้อมูลแบบกำหนดค่าตายตัวใน ComboBoxColumn"
category: gridview
tags: ["ComboBoxColumn"]
aliases: ["insert", "add", "บันทึก", "save"]
languages: ["csharp"]
source_rows: ["0.30"]
---

# เพิ่มข้อมูลแบบกำหนดค่าตายตัวใน ComboBoxColumn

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
