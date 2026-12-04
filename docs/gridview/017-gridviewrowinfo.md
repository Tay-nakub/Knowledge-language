---
title: "ส่งข้อมูลทั้งแถวกลับไปหน้าที่เรียก (GridViewRowInfo)"
category: gridview
tags: ["GridViewRowInfo", "ส่งค่าข้ามหน้า"]
aliases: ["บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["0.22"]
---

# ส่งข้อมูลทั้งแถวกลับไปหน้าที่เรียก (GridViewRowInfo)

```csharp
public GridViewRowInfo dgvRow; //ประกาศตัวแปล dgvRow เป็น public เพื่อให้ form อื่นเห็นแล้วเอาตัวแปลไปใช้ได้

if (gvEditCutOff.SelectedRows.Count > 0)
{
              dgvRow = gvEditCutOff.CurrentRow;//ส่งข้อมูลทั้งแถว
              this.Close();
}
```
