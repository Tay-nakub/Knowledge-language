---
title: "ปรับความกว้างคอลัมน์ตามข้อความ (BestFitColumns)"
category: gridview
tags: ["BestFitColumns", "AutoSizeRows"]
aliases: ["culumns", "cullom"]
languages: ["csharp"]
source_rows: ["2.73"]
---

# ปรับความกว้างคอลัมน์ตามข้อความ (BestFitColumns)

```csharp
Auto Column ใช้ BestFitColumns()
คู่กับ AutoSizeRow
```

```csharp
BestFitColumns(BestFitColumnMode.AllCells)

dgvBorrow_1.Templates.BestFitcolumns();

this.dgvSelectionVendors.Columns[1].BestFit(); //แค่ Culumn ที่ 1
this.dgvSelectionVendors.Columns[9].Width = 150; ปรับขนาดเอง

คู่กับ

หรือใช้ Code ดังด้านล่างนี้
radGridView1.MasterTemplate.BestFitColumns(Telerik.WinControls.UI.BestFitColumnMode.AllCells);
```

![ปรับความกว้างคอลัมน์ตามข้อความ (BestFitColumns)](../../images/113-bestfitcolumns-1.png)
