---
title: "กด Tab แล้วเพิ่มแถวใหม่ใน GridView"
category: gridview
tags: ["tab", "add row", "CellEndEdit"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "insert", "add", "บันทึก", "save", "row", "บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["2.120"]
---

# กด Tab แล้วเพิ่มแถวใหม่ใน GridView

```csharp
private void MasterTemplate_CellEndEdit(object sender, GridViewCellEventArgs e)
{

            SendKeys.Send("{ENTER}");
}
```
