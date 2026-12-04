---
title: "MultiColumnComboBox ค้นหาในตัวเอง (AutoFilter / AutoComplete)"
category: combobox
tags: ["AutoFilter", "AutoCompleteMode", "search"]
aliases: ["muticolumncombobox", "muticombobox", "multicombobox", "มัลติคอมโบ", "datetime", "date", "วันที่", "วันเดือนปี", "เวลา", "time", "timespan", "ฟิวเตอร์", "กรอง", "find"]
languages: ["csharp"]
source_rows: ["2.40", "2.56"]
---

# MultiColumnComboBox ค้นหาในตัวเอง (AutoFilter / AutoComplete)

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การใช้ MultiColumnComBoBox  เวลามีการเปลี่ยนแปลงให้โหลดข้อมูลใน MultiColumnComBoBox ด้วย

```csharp
D.MultiColumnComboBoxElement.AutoCompleteMode = AutoCompleteMode.SuggestAppend;
FilterDescriptor descriptor = new FilterDescriptor(D.EditorControl.Columns[1].Name, FilterOperator.StartsWith, string.Empty);
D.EditorControl.FilterDescriptors.Add(descriptor);
D.Text = "";

//D คือตัวแปร
```

## การใช้ muticombobox

ค้นหาตัวมันเอง

```csharp
  this.cboTRDocument.AutoFilter = true;
this.cboTRDocument.DisplayMember = "DocNo";
FilterDescriptor filter = new FilterDescriptor();
filter.PropertyName = this.cboTRDocument.DisplayMember;
filter.Operator = FilterOperator.Contains;
this.cboCustomerCode.EditorControl.MasterTemplate.FilterDescriptors.Clear();
this.cboTRDocument.EditorControl.MasterTemplate.FilterDescriptors.Add(filter);
```
