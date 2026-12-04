---
title: "วนอ่านข้อมูลทีละแถวจาก GridView"
category: gridview
tags: ["foreach", "Rows", "GridViewRowInfo"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "select", "ดึงข้อมูล", "query", "คิวรี", "row", "บรรทัด", "บันทัด", "loop", "วนลูป", "while", "cursor", "fetch"]
languages: ["csharp"]
source_rows: ["2.9", "2.24"]
---

# วนอ่านข้อมูลทีละแถวจาก GridView

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## เอาข้อมูล ทีละ Row

```csharp
foreach (GridViewRowInfo rowInfo in gvComputerAsset.Rows)
{
check = Convert.ToBoolean(rowInfo.Cells["PrintAsset"].Value);
if (!check)
{
int ID = Convert.ToInt32(rowInfo.Cells["ID"].Value);
string bbb = Convert.ToString(rowInfo.Cells["ITAsset"].Value);
MessageBox.Show(ID.ToString() + bbb);
GetData.SP_1009_EQU_UpdatePrintAsset(ID, true);
}
}
```

## การดึงข้อมูลออกจาก gridview แบบ ใช้ row

```csharp
foreach (GridViewRowInfo rowInfo in gvBorrow.Rows)
{
ITAsset = Convert.ToString(rowInfo.Cells["ITAsset"].Value);
Detail = Convert.ToString(rowInfo.Cells["Detail"].Value);
EMPIDDetail = Convert.ToString(rowInfo.Cells["EMPID"].Value);
EMPName = Convert.ToString(rowInfo.Cells["EMPName"].Value);
```
