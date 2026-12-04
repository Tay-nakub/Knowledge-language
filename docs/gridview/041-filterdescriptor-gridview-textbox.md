---
title: "FilterDescriptor กรองข้อมูล GridView จาก TextBox"
category: gridview
tags: ["FilterDescriptor", "filter", "search"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "ฟิวเตอร์", "ค้นหา", "find"]
languages: ["csharp"]
source_rows: ["1.3"]
---

# FilterDescriptor กรองข้อมูล GridView จาก TextBox

```csharp
FilterDescriptor filter1 = new FilterDescriptor();
filter1.Operator = FilterOperator.Contains;   => เงื่อนไข equal ,not equal
filter1.Value = txtDocNo.Text;  =>> ข้อความที่ Filter
filter1.IsFilterEditor = true;
this.dgvData.Columns["ReqNo"].FilterDescriptor = filter1;   => Column ที่ใช้
```
