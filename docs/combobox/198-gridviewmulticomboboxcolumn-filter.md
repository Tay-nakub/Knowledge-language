---
title: "GridViewMultiComboBoxColumn ให้ Filter ตัวเอง"
category: combobox
tags: ["MultiComboBoxColumn", "filter"]
aliases: ["ฟิวเตอร์", "กรอง", "search", "ค้นหา", "find"]
languages: ["csharp"]
source_rows: ["3.42"]
---

# GridViewMultiComboBoxColumn ให้ Filter ตัวเอง

ให้ กFilter ตัวเอง

```csharp
private void Load_Item(string SupplierCode)
{

    //// GridViewMultiComboBoxColumn
    try
    {
        var G = (from a in dbclass.getWH.B_002_Items_Select("", "", SupplierCode, "", 0) select a).ToList();
        //gvTransferEqu.Columns["Type/Name"].DataSource = G;
        GridViewMultiComboBoxColumn Comcol = (GridViewMultiComboBoxColumn)dgvDataDetail.Columns["dgvPartNo"];
        Comcol.DataSource = G;
        Comcol.DisplayMember = "ItemNo";
        Comcol.ValueMember = "ItemNo";
        Comcol.DropDownStyle = RadDropDownStyle.DropDownList;
        Comcol.AllowFiltering = true;
        //this.dgvDataDetail.CellBeginEdit += new GridViewCellCancelEventHandler(dgvDataDetail_CellBeginEdit);
        Comcol.ReadOnly = false;
        Comcol.DropDownStyle = Telerik.WinControls.RadDropDownStyle.DropDown;
        Comcol.FilteringMode = GridViewFilteringMode.DisplayMember;

        //this.dgvDataDetail.CellEditorInitialized += MasterTemplate_CellEditorInitialized;
    }
    catch { }

}

private void dgvDataDetail_CellBeginEdit(object sender, GridViewCellCancelEventArgs e)
{
    try
    {
        if (e.Column.Name.Equals("dgvPartNo"))
        {
            /////////////มีการ เคลียร์ การ Add ก่อน แล้วค่อย Add ใหม่////////////////
            //Row = e.RowIndex;
            RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
            Comcol.Columns.Clear();

            //RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
            Comcol.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
            Comcol.DropDownWidth = 450;
            Comcol.DropDownHeight = 200;
            //Comcol.EditorControl.BestFitColumns(BestFitColumnMode.AllCells);
            Comcol.EditorControl.AutoSizeColumnsMode = GridViewAutoSizeColumnsMode.Fill;
            //ปรับอัตโนมัติ
            //Comcol.EditorControl.AutoGenerateColumns = false;
            //Comcol.BestFitColumns(true, true);
            Comcol.AutoFilter = true;

            //Comcol.EditorControl.AllowAddNewRow = true;
            Comcol.EditorControl.EnableFiltering = true;
            Comcol.EditorControl.ReadOnly = false;
            Comcol.ClearFilter();

            //Comcol.DisplayMember = "ItemNo";
            //Comcol.ValueMember = "ItemNo";

            // //----------------------------- ปรับโดยกำหนดเอง
            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
            {
                HeaderText = "Part No",
                Name = "ItemNo",
                FieldName = "ItemNo",
                Width = 100,
                AllowFiltering = true,
                ReadOnly = false
            }
           );
            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
            {
                HeaderText = "Description",
                Name = "Description",
                FieldName = "Description",
                Width = 300,
                AllowFiltering = true,
                ReadOnly = false

            }
           );

        //dgvDataDetail.CellEditorInitialized += MasterTemplate_CellEditorInitialized;

        }
    }
    catch { }

}

//////////////////////////////////////

// คำสั่งให้ Filter ตัวเอง ด้านล่าง
private void MasterTemplate_CellEditorInitialized(object sender, GridViewCellEventArgs e)
{

    RadMultiColumnComboBoxElement mccbEl = e.ActiveEditor as RadMultiColumnComboBoxElement;
    if (mccbEl != null)
    {
        mccbEl.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
        mccbEl.DropDownMinSize = new Size(550, 300);
        mccbEl.DropDownMaxSize = new Size(550, 300);

        mccbEl.AutoSizeDropDownToBestFit = false;
        mccbEl.DropDownAnimationEnabled = false;
        mccbEl.AutoFilter = true;
        FilterDescriptor filterDescriptor = new FilterDescriptor(mccbEl.DisplayMember, FilterOperator.Contains, string.Empty);
        mccbEl.EditorControl.MasterTemplate.FilterDescriptors.Add(filterDescriptor);
    }

}
    }
---------------------------------------
```
