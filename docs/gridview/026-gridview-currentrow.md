---
title: "หาแถวและค่าคอลัมน์ปัจจุบันใน GridView (CurrentRow)"
category: gridview
tags: ["CurrentRow", "telerik"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "บรรทัด", "บันทัด", "column", "culumns", "cullom", "teltrik", "telelik", "rad"]
languages: ["csharp"]
source_rows: ["0.31", "2.25"]
---

# หาแถวและค่าคอลัมน์ปัจจุบันใน GridView (CurrentRow)

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## RadDatagridview ของ telerik

เป็นการเช็คว่าปัจจุบันอยู่ที่ row ไหน และ cullom นั้นมีค่าเป็นอ่ะไร

```csharp
int a = Convert.ToInt16(gvComposition.CurrentRow.Cells["ID"].Value);
```

## Current ปัจจุบัน

```csharp
ITAsset = Convert.ToString((gvBorrow.CurrentRow.Cells["ITAsset"].Value));
```
