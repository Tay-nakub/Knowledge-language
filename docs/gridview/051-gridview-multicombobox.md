---
title: "GridView แบบ MultiComboBox รับค่าจากฐานข้อมูล"
category: gridview
tags: ["MultiComboBoxColumn", "multicolumncombobox"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "muticolumncombobox", "muticombobox", "multicolumn", "มัลติคอมโบ"]
languages: ["csharp"]
source_rows: ["2.5"]
---

# GridView แบบ MultiComboBox รับค่าจากฐานข้อมูล

```csharp
var G = (from a in GetData.SP_Req_2013_ITService_TransferEquTypeNameSelect() select a).ToList();
//gvTransferEqu.Columns["Type/Name"].DataSource = G;
GridViewMultiComboBoxColumn Comcol = (GridViewMultiComboBoxColumn)gvTransferEqu.Columns["Type/Name"];
Comcol.DataSource = G;
Comcol.DisplayMember = "Type";
Comcol.DropDownStyle = RadDropDownStyle.DropDownList;

//-------------------------------------------------
การปรับขนาด ของตัว column
//-------------------------------------------------
private void gvTransferEqu_CellBeginEdit(object sender, GridViewCellCancelEventArgs e)
{
if (e.Column.Name.Equals("Type/Name"))
{
RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
Comcol.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
Comcol.DropDownWidth = 250;
Comcol.DropDownHeight = 150;
//Comcol.EditorControl.BestFitColumns(BestFitColumnMode.AllCells);
//ปรับอัตโนมัติ
Comcol.EditorControl.AutoGenerateColumns = false;
//----------------------------- ปรับโดยกำหนดเอง
Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
{
HeaderText = "Type",
Name = "Type",
FieldName  = "Type",
Width = 200
});
}
}

////////////ปรับขนาด
if (e.Column.Name.Equals("Maker"))
{
    RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
    Comcol.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
    Comcol.DropDownWidth = 360;
    Comcol.DropDownHeight = 400;
    //Comcol.EditorControl.BestFitColumns(BestFitColumnMode.AllCells);
    Comcol.EditorControl.AutoGenerateColumns = true;
    Comcol.BestFitColumns(true, true);

}

//ตัวอย่างถ้ามีมากกว่า 1 Colum
private void MasterTemplate_CellBeginEdit(object sender, GridViewCellCancelEventArgs e)
{
    try
    {
        if (e.Column.Name.Equals("ReqName"))
        {
            RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
            Comcol.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
            Comcol.DropDownWidth = 350;
            Comcol.DropDownHeight = 200;
            //Comcol.EditorControl.BestFitColumns(BestFitColumnMode.AllCells);
            //ปรับอัตโนมัติ
            Comcol.EditorControl.AutoGenerateColumns = false;
            //----------------------------- ปรับโดยกำหนดเอง
            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
            {
                HeaderText = "ReqName",
                Name = "Reqname",
                FieldName = "ReqName",
                Width = 150
            }
           );
            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
            {
                HeaderText = "Type",
                Name = "Type",
                FieldName = "Type",
                Width = 150
            }
           );

        }
    }
    catch (Exception ex) { MessageBox.Show(ex.Message); }

}

/////////////มีการ เคลียร์ การ Add ก่อน แล้วค่อย Add ใหม่////////////////
Row = e.RowIndex;
RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
Comcol.Columns.Clear();
if (e.Column.Name.Equals("RgoupCatalogID"))
{
    //RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
    Comcol.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
    Comcol.DropDownWidth = 450;
    Comcol.DropDownHeight = 200;
    //Comcol.EditorControl.BestFitColumns(BestFitColumnMode.AllCells);
    //ปรับอัตโนมัติ
    Comcol.EditorControl.AutoGenerateColumns = false;
    //Comcol.BestFitColumns(true, true);

   // //----------------------------- ปรับโดยกำหนดเอง
    Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
    {
        HeaderText = "Group Name",
        Name = "GroupName",
        FieldName = "GroupName",
        Width = 170
    }
   );
    Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
    {
        HeaderText = "Type",
        Name = "Type",
        FieldName = "Type",
        Width = 200
    }
   );
}

//การ เพิ่มแบบใช้ชื่อ และให้มีการปรับขนาดตามจำนวนของข้อความ

private void MasterTemplate_CellBeginEdit(object sender, GridViewCellCancelEventArgs e)
{
    try
    {
        if (e.Column.Name.Equals("ReqName"))
        {
            RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
            Comcol.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
            Comcol.DropDownWidth = 350;
            Comcol.DropDownHeight = 200;
            //Comcol.EditorControl.BestFitColumns(BestFitColumnMode.AllCells);
            //ปรับอัตโนมัติ
            Comcol.EditorControl.AutoGenerateColumns = false;
            //----------------------------- ปรับโดยกำหนดเอง

            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn("Reqname"));
            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn("Type"));
           // Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
           // {
           //     HeaderText = "ReqName",
           //     Name = "Reqname",
           //     FieldName = "ReqName",
           //     Width = 150
           // }
           //);
           // Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
           // {
           //     HeaderText = "Type",
           //     Name = "Type",
           //     FieldName = "Type",
           //     Width = 150
           // }
           //);
            Comcol.AutoSizeDropDownToBestFit = true;
        }
    }
    catch {}

}
```
