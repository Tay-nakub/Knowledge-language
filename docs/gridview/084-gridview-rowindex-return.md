---
title: "GridView: แถวใหม่มี RowIndex -1 ต้อง return ก่อน"
category: gridview
tags: ["RowIndex", "add row"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "insert", "เพิ่ม", "add", "บันทึก", "save", "บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["2.41"]
---

# GridView: แถวใหม่มี RowIndex -1 ต้อง return ก่อน

```csharp
if (e.RowIndex < 0)
return;
```
