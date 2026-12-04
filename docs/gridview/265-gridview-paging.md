---
title: "แบ่งหน้า GridView (Paging)"
category: gridview
tags: ["paging", "EnablePaging"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด"]
languages: ["csharp"]
source_rows: ["3.112"]
---

# แบ่งหน้า GridView (Paging)

Paging

ตัวอย่างโปรแกรม Stock Manament Customer

```csharp
dgvData.EnablePaging = true;//เปิดใช้งาน Paging
dgvData.PageSize = 10;//จำนวน Row ใน Page
this.dgvData.GridViewElement.PagingPanelElement.NumericButtonsCount = (int)10; //จำนวนตัวเลขที่เลือกได้ใน Page
this.dgvData.GridViewElement.PagingPanelElement.ForeColor = Color.White;
```

![แบ่งหน้า GridView (Paging)](../../images/265-gridview-paging-1.png)

![แบ่งหน้า GridView (Paging)](../../images/265-gridview-paging-2.png)
