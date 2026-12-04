---
title: "ใช้ ContextMenu ของเราเองแทนของ GridView"
category: gridview
tags: ["ContextMenu"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด"]
languages: ["csharp"]
source_rows: ["2.16", "2.18"]
---

# ใช้ ContextMenu ของเราเองแทนของ GridView

Behavior
Allow CellContextMenu = false
AllowCoumnHeaderContextMenu  = false

```csharp
if (e.KeyCode == Keys.Delete)
{
    LoadData("");
}
```
