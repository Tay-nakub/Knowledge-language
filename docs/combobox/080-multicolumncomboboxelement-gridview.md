---
title: "MultiColumnComboBoxElement แบบหลายคอลัมน์ (นอก GridView)"
category: combobox
tags: ["MultiColumnComboBox", "SelectedIndexChanged"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "muticolumncombobox", "muticombobox", "multicombobox", "มัลติคอมโบ", "culumns", "cullom"]
languages: ["csharp"]
source_rows: ["2.37"]
---

# MultiColumnComboBoxElement แบบหลายคอลัมน์ (นอก GridView)

การใช้  selectedIndexChanged คู่กันและใส่ code นี้จะทำให้ สามารถคนหาคำได้และกรอกคำที่ เราพิมพ์ใส่

Clear Filter

```csharp
try
{
    //MessageBox.Show(cbodept.Text);
    var G = (from a in GetData.sp_1027_Select_Emp_formDept(cbdept) select a).ToList();
    cboUser.DataSource = G;
    cboUser.MultiColumnComboBoxElement.DropDownWidth = 365;
    cboUser.MultiColumnComboBoxElement.EditorControl.Columns[0].Width = 50;
    cboUser.MultiColumnComboBoxElement.EditorControl.Columns[1].Width = 100;
    cboUser.MultiColumnComboBoxElement.EditorControl.Columns[2].Width = 100;
    cboUser.MultiColumnComboBoxElement.EditorControl.Columns[3].Width = 70;
    cboUser.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
    cboUser.DropDownMinSize = new Size(350, 200);
    cboUser.Text = "";
    cboUser.SelectedIndex = -1;
}
catch { }

-----------------------------------------------------------------------------
private void cboUser_SelectedIndexChanged(object sender, EventArgs e)
 {
     this.cboUser.AutoFilter = true;
     this.cboUser.DisplayMember = "EMP_NAME";
     FilterDescriptor filter = new FilterDescriptor();
     filter.PropertyName = this.cboUser.DisplayMember;
     filter.Operator = FilterOperator.Contains;
this.cboCustomerCode.EditorControl.MasterTemplate.FilterDescriptors.Clear();
     this.cboUser.EditorControl.MasterTemplate.FilterDescriptors.Add(filter);
 }
```
