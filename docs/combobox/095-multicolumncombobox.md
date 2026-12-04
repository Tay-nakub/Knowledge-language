---
title: "MultiColumnComboBox เลือกคอลัมน์ที่จะแสดง"
category: combobox
tags: ["MultiColumnComboBox", "columns"]
aliases: ["muticolumncombobox", "muticombobox", "multicombobox", "มัลติคอมโบ", "culumns", "cullom"]
languages: ["csharp"]
source_rows: ["2.52"]
---

# MultiColumnComboBox เลือกคอลัมน์ที่จะแสดง

```csharp
หมายเหตุ แดงด้านบน คือ ระบุ ฟิวที่ต้องการ

ในส่วนของ SelectedIndexChanged เมื่อทำการเลือกข้อมูลแล้ว จะทำการเลือก Select value ที่กำหนดไว้เบื่องต้น
```

```csharp
try
{
    var G = (from a in GetData.sp_1000_Select_Master_IT_Group_Equ() select a).ToList();
    cboGroup.DataSource = G;
    cboGroup.ValueMember = "ID";
    cboGroup.MultiColumnComboBoxElement.DropDownWidth = 235;
    cboGroup.MultiColumnComboBoxElement.EditorControl.Columns[0].Width = 40;
    cboGroup.MultiColumnComboBoxElement.EditorControl.Columns[1].Width = 150;
    cboGroup.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
    cboGroup.DropDownMinSize = new Size(235, 200);
    cboGroup.Text = "";
    cboGroup.SelectedIndex = -1;
}
catch { }

private void cboGroup_SelectedIndexChanged(object sender, EventArgs e)
{
laGroup.Text = cboGroup.Text;
    string IDGroup = Convert.ToString(cboGroup.SelectedValue);
    laIDGroup.Text = IDGroup;
}

private void LoadDepartment()
{
    try
    {

        string UserID_temp = ConnectDB.ConnectDB.user;
        if (!UserID_temp.Equals(""))
        {
            //var G = (from ix in dbclass.getDb._1_Department_Select() select ix).ToList();
            var G = (from ix in dbclass.getDb.A105_Department_More_Select(UserID_temp) select ix).ToList();

            cboDepartment.DataSource = G;
            cboDepartment.ValueMember = "Department";
            cboDepartment.MultiColumnComboBoxElement.DropDownWidth = 180;
            cboDepartment.MultiColumnComboBoxElement.EditorControl.Columns[0].Width = 130;
            //cboDepartment.MultiColumnComboBoxElement.EditorControl.Columns[1].Width = 130;
            //cboDepartment.MultiColumnComboBoxElement.EditorControl.Columns[0].IsVisible = false;
            //cboDepartment.MultiColumnComboBoxElement.EditorControl.Columns[2].IsVisible = false;
            //cboDepartment.MultiColumnComboBoxElement.EditorControl.Columns[3].IsVisible = false;

            cboDepartment.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
            cboDepartment.DropDownMinSize = new Size(150, 180);
            cboDepartment.Text = "";
            cboDepartment.SelectedIndex = -1;

            this.cboDepartment.AutoFilter = true;
            this.cboDepartment.DisplayMember = "Department";
            FilterDescriptor filter = new FilterDescriptor();
            filter.PropertyName = this.cboDepartment.DisplayMember;
            filter.Operator = FilterOperator.Contains;
            this.cboDepartment.EditorControl.MasterTemplate.FilterDescriptors.Clear();
            this.cboDepartment.EditorControl.MasterTemplate.FilterDescriptors.Add(filter);

            if (G.Count > 1)
                cboDepartment.Enabled = true;
        }
    }
    catch (Exception ex) { dbclass.Error(ex.Message); dbclass.getDb.A00_ErrorLog("ViewPR", ex.ToString(), ConnectDB.ConnectDB.user); }
```
