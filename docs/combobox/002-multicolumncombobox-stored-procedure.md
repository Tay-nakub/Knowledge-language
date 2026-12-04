---
title: "MultiColumnComboBox ดึงข้อมูลจาก Stored Procedure มาแสดง"
category: combobox
tags: ["MultiColumnComboBox", "stored procedure", "DataSource"]
aliases: ["muticolumncombobox", "muticombobox", "multicombobox", "มัลติคอมโบ", "sp", "สโต", "สโตร์", "select", "query", "คิวรี"]
languages: ["csharp"]
source_rows: ["0.4", "2.34"]
---

# MultiColumnComboBox ดึงข้อมูลจาก Stored Procedure มาแสดง

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การใช้ MuticolumnComboBox โดยค่าได้จากการ select จาก database  ขึ้นมาโชว์

```csharp
var G = (from a in GetData.sp_1006_Dept_Select() select a).ToList();
cbodept.DataSource = G;
cbodept.MultiColumnComboBoxElement.DropDownWidth = 150;                cbodept.MultiColumnComboBoxElement.EditorControl.Columns[0].Width = 100;
 cbodept.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
 cbodept.DropDownMinSize = new Size(140, 200);
 cbodept.Text = "";
```

## การใช้ multicolumncombobox

```csharp
//var G = (from a in GetData.sp_1050_StatusGroup_Select() select a).ToList();
//ddl_Status.DataSource = G;
//ddl_Status.MultiColumnComboBoxElement.DropDownWidth = 170;
//ddl_Status.MultiColumnComboBoxElement.EditorControl.Columns[0].Width = 150;
//ddl_Status.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
//ddl_Status.DropDownMinSize = new Size(170, 130);
////cboStatus.Text = "";
//ddl_Status.Text = "Active";
```
