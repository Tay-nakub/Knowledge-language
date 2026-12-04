---
title: "MultiColumnComboBox ซ่อนบางคอลัมน์"
category: combobox
tags: ["MultiColumnComboBox", "IsVisible"]
aliases: ["muticolumncombobox", "muticombobox", "multicombobox", "มัลติคอมโบ", "culumns", "cullom"]
languages: ["csharp"]
source_rows: ["2.118"]
---

# MultiColumnComboBox ซ่อนบางคอลัมน์

ปิดใม่โชว์บาง Column

```csharp
cboRequester.DataSource = null;
var G = (from a in GetData.sp_243_Drawing_001_Employee_Select("","","","") select a).ToList();
if (G.Count > 0)
{
    cboRequester.DataSource = G;
    cboRequester.ValueMember = "EMP_ID";
    cboRequester.MultiColumnComboBoxElement.DropDownWidth = 450;
    cboRequester.MultiColumnComboBoxElement.EditorControl.Columns[0].Width = 40;
    cboRequester.MultiColumnComboBoxElement.EditorControl.Columns[1].Width = 155;
    cboRequester.MultiColumnComboBoxElement.EditorControl.Columns[2].Width = 100;
    cboRequester.MultiColumnComboBoxElement.EditorControl.Columns[6].Width = 100;
    cboRequester.MultiColumnComboBoxElement.EditorControl.Columns[3].IsVisible = false;
    cboRequester.MultiColumnComboBoxElement.EditorControl.Columns[4].IsVisible = false;
    cboRequester.MultiColumnComboBoxElement.EditorControl.Columns[5].IsVisible = false;
    cboRequester.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
    cboRequester.DropDownMinSize = new Size(450, 200);
    cboRequester.Text = "";
    cboRequester.SelectedIndex = -1;
}
```
