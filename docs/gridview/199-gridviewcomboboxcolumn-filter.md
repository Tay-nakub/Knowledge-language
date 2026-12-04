---
title: "GridViewComboBoxColumn กับ Filter"
category: gridview
tags: ["ComboBoxColumn", "filter"]
aliases: ["ฟิวเตอร์", "กรอง", "search", "ค้นหา", "find"]
languages: ["csharp"]
source_rows: ["3.43"]
---

# GridViewComboBoxColumn กับ Filter

Filter

```csharp
//GridViewComboBoxColumn
try
{

    GridViewComboBoxColumn comboColumn = (GridViewComboBoxColumn)dgvDataDetail.Columns["dgvPartNo"];
    var G = (from a in dbclass.getWH.B_002_Items_Select("", "", "", txtMakerNo.Text, 0) select a).ToList();

    List<string> aaa = new List<string>();
    aaa.AddRange(G.Select(o => o.ItemNo));
    comboColumn.DataSource = aaa;
}

catch (Exception ex) { MessageBox.Show(ex.Message); }
```

![GridViewComboBoxColumn กับ Filter](../../images/199-gridviewcomboboxcolumn-filter-1.png)
