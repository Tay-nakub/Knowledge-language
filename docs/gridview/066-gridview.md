---
title: "ลบแถวใน GridView (แถวปัจจุบัน / หลายแถว)"
category: gridview
tags: ["delete row", "SelectedRows", "MultiSelect"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "delete", "remove", "truncate", "row", "บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["2.22", "2.39", "3.33"]
---

# ลบแถวใน GridView (แถวปัจจุบัน / หลายแถว)

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การลบ row ปัจจุบัน gridview

```csharp
แบบที่ 1
dvCutoff.Rows.Remove(dvCutoff.CurrentRow);
แบบที่ สอง
if (this.gvTransition.SelectedRows.Count > 0)
{
gvTransition.Rows.RemoveAt(this.gvTransition.SelectedRows[0].Index);
}

gvTransition.CurrentRow.Delete();
```

## การใช้ gridview ให้เลือกได้หลายบรรทัด เพื่อลบหลาย Row

โดยต้องเลือกให้เป็น

```csharp
dvCutoff.SelectedRows.ToList().ForEach(o => dvCutoff.Rows.Remove(o));
```

![ลบแถวใน GridView (แถวปัจจุบัน / หลายแถว)](../../images/066-gridview-1.png)

## การลบ row ใน grid view

Delete

โดยใช้ add เข้า list  แล้ว ลบ gridview

```csharp
try
{
    this.Cursor = Cursors.WaitCursor;
    if (BaseClass.ToDel())
    {
        int id = 0;
        //int Around = 0;
        List<GridViewRowInfo> eelist = new List<GridViewRowInfo>();
        foreach (GridViewRowInfo rowInfo in dgvData.Rows)//datagridview save ที่ละแถว
        {
                int.TryParse(Convert.ToString(rowInfo.Cells["dgvid"].Value), out id);

                if (id > 0)
                {
                    ConnectionDB.GetData.sp_243_Billing_005_Setting_Detail_Del(id);

                }
                else
                    eelist.Add(rowInfo);
        }

        foreach (var ee in eelist)
            dgvData.Rows.Remove(ee);

    }
}
catch (Exception ex) { MessageBox.Show(ex.Message); }
finally { this.Cursor = Cursors.Default; }
```
