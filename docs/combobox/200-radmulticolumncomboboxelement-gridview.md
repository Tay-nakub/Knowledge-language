---
title: "ดึงค่าจาก RadMultiColumnComboBoxElement ใน GridView"
category: combobox
tags: ["MultiColumnComboBox", "gridview"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "muticolumncombobox", "muticombobox", "multicombobox", "มัลติคอมโบ"]
languages: ["csharp"]
source_rows: ["3.44"]
---

# ดึงค่าจาก RadMultiColumnComboBoxElement ใน GridView

RadMultiColumnComboBoxElement

การดึงค่าจาก multicolumn

```csharp
dataTruckCodeTrip = new DataTable();
dataTruckCodeTrip.Columns.Add("TruckCode", typeof(string));
dataTruckCodeTrip.Columns.Add("Trip", typeof(string));
dataTruckCodeTrip.Columns.Add("idTruckCode", typeof(string));

private void LoadTruckCode()
{
    try
    {

        if (dataTruckCodeTrip.Rows.Count > 0)
        {

            GridViewComboBoxColumn comboColumn = (GridViewComboBoxColumn)dgvDataSupplierCollect.Columns["TruckCode"];
            comboColumn.DataSource = null;

            comboColumn.ValueMember = "TruckCode";
            comboColumn.DisplayMember = "TruckCode";
            comboColumn.DataSource = dataTruckCodeTrip;
            comboColumn.DropDownStyle = RadDropDownStyle.DropDownList;
        }
    }
    catch (Exception ex)
    {
        BaseClass.Message.Error(ex.Message);
        BaseClass.Add_Errorlog("Action : " + System.Reflection.MethodBase.GetCurrentMethod().Name + " \n " + ex.ToString(), this.Name);
    }
    finally { BaseClass.ClearMemory(); }
}

private void MasterTemplate_CellBeginEdit(object sender, GridViewCellCancelEventArgs e)
{
try
{

    //if (e.Column.Name == "dgvItemNo")
    //{
    //    RadButtonElement radButtonElement = new RadButtonElement();
    //    radButtonElement.Font = font;
    //    radButtonElement.Text = "...";
    //    radButtonElement.Click += new EventHandler(radButtonElement_Click);
    //    this.dgvData.CurrentCell.Children.Add(radButtonElement);
    //}

    //else if (dgvData.Columns["TruckCode"].Index == e.ColumnIndex)
    {

        #region TruckCode
        if (e.Column.Name.Equals("TruckCode"))
        {
            RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
            Comcol.Columns.Clear();
            //RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
            Comcol.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
            Comcol.DropDownWidth = 300;
            Comcol.DropDownHeight = 200;
            //Comcol.EditorControl.BestFitColumns(BestFitColumnMode.AllCells);
            //ปรับอัตโนมัติ
            Comcol.EditorControl.AutoGenerateColumns = false;
            //----------------------------- ปรับโดยกำหนดเอง
            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
            {
                HeaderText = "TruckCode",
                Name = "TruckCode",
                FieldName = "TruckCode",
                Width = 100
            }
           );
            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
            {
                HeaderText = "Trip",
                Name = "Trip",
                FieldName = "Trip",
                Width = 60
            }
           );
            Comcol.EditorControl.Columns.Add(new GridViewTextBoxColumn
            {
                HeaderText = "id",
                Name = "id",
                FieldName = "idTruckCode",
                Width = 50
            }
           );
        }
        #endregion
    }

}
catch (Exception ex)
{
    BaseClass.Message.Error(ex.Message);
    //BaseClass.Add_Errorlog(this.Name + " : " + System.Reflection.MethodBase.GetCurrentMethod().Name, ex.ToString());
    BaseClass.Add_Errorlog("Action : " + System.Reflection.MethodBase.GetCurrentMethod().Name + " \n " + ex.ToString(), this.Name);
}
finally { BaseClass.ClearMemory(); }
}

private void MasterTemplate_CellEndEdit(object sender, GridViewCellEventArgs e)
{
    try
    {
        dgvDataSupplierCollect.EndEdit();
        if (e.RowIndex >= 0)
        {

            if (dgvDataSupplierCollect.Columns["TruckCode"].Index == e.ColumnIndex)
            {
                // Get the selected TruckCode (ValueMember)

                var selectedTruckCodeb = e.Row.Cells["TruckCode"].Value?.ToString();

                RadMultiColumnComboBoxElement Comcol = (RadMultiColumnComboBoxElement)e.ActiveEditor;
                if(Comcol != null)
                {
                    var selectedTrip = Comcol.EditorControl.CurrentRow?.Cells["Trip"].Value?.ToString();

                    if (!string.IsNullOrEmpty(selectedTrip))
                    {
                        // อัปเดตค่า Trip ใน RadGridView
                        e.Row.Cells["Trip"].Value = selectedTrip;
                        //dgvDataSupplierCollect.Rows[e.RowIndex].Cells["Trip"].Value = = selectedTrip;
                    }
                    foreach (DataRow dr in dataTruckCodeTrip.Rows)
                    {
                        if (BaseClass.TSt(dr["TruckCode"]) == BaseClass.TSt(dgvDataSupplierCollect.Rows[e.RowIndex].Cells["TruckCode"].Value))
                        {
                            dgvDataSupplierCollect.Rows[e.RowIndex].Cells["idTruckCode"].Value = BaseClass.TInt(dr["idTruckCode"]);

                            break;
                        }
                    }

                    dgvDataSupplierCollect.Rows[e.RowIndex].Cells["edit"].Value = true;
                }

                //------------------------

            }

        }
    }
    catch (Exception ex) { BaseClass.Message.Error(ex.Message);
        BaseClass.Add_Errorlog(this.Name + " : " + System.Reflection.MethodBase.GetCurrentMethod().Name, ex.ToString()); }
    finally
    {
        BaseClass.ClearMemory();
        this.Cursor = Cursors.Default;
    }
}
```
