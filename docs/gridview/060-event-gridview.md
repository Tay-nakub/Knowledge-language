---
title: "ผูก Event ของ GridView ด้วยโค้ด (+=)"
category: gridview
tags: ["event", "UserDeletedRow"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด"]
languages: ["csharp"]
source_rows: ["2.14"]
---

# ผูก Event ของ GridView ด้วยโค้ด (+=)

(เรียกฟังก์ชั่นระบบ)

```csharp
//dvCutoff.UserDeletedRow += new GridViewRowEventHandler(dvCutoff_UserDeletedRow);

//foreach (GridViewRowInfo dgvRow in dgvTransferEqu1.Rows)
//{
//    GridViewCellEventArgs ee = new GridViewCellEventArgs(dgvRow, dgvTransferEqu1.Columns["IDEQU"], null);
//    MasterTemplate_CellEndEdit(null, ee);
//}

GridViewCellEventArgs ee = new GridViewCellEventArgs(dgvData.Rows[dgvData.Rows.Count-1], dgvData.Columns["dgvDays"], null);
//    MasterTemplate_CellEndEdit(null, ee);
dgvData_CellEndEdit(null,ee);
```
