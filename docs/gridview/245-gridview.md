---
title: "ปรับความสูงแถวและหัวคอลัมน์ใน GridView"
category: gridview
tags: ["RowHeight", "TableHeaderHeight"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "row", "บรรทัด", "บันทัด", "column", "culumns", "cullom", "header", "herder", "หัวตาราง"]
languages: ["csharp"]
source_rows: ["3.91", "3.119"]
---

# ปรับความสูงแถวและหัวคอลัมน์ใน GridView

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Gridview หากต้องการกำหนดความสูงของ Row

```csharp
//กำหนดขนาดความสูง Row
this.radGridView1.CreateRowInfo += new GridViewCreateRowInfoEventHandler(radGridView1_CreateRowInfo);

private void radGridView1_CreateRowInfo(object sender, GridViewCreateRowInfoEventArgs e)
{
    e.RowInfo.Height = 28;
}
```

## ปรับขนาด Herder

Gridview size
ความสูง
หัวคอลัมน์ (Column)

```csharp
//TableHeaderHeight
dgvData.TableElement.TableHeaderHeight = 50;
```

![ปรับความสูงแถวและหัวคอลัมน์ใน GridView](../../images/245-gridview-1.png)
