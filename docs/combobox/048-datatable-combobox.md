---
title: "ผูก DataTable เข้า ComboBox"
category: combobox
tags: ["DataTable", "DataSource"]
aliases: ["compobox", "dropdown", "ddl", "dropdownlist", "raddropdown", "ดรอปดาวน์", "data table", "datable"]
languages: ["csharp"]
source_rows: ["2.2"]
---

# ผูก DataTable เข้า ComboBox

```csharp
            Create the data source and fill some data
DataTable table = new DataTable();
table.Columns.Add("Type", typeof(string));
table.Rows.Add("Mobile");
table.Rows.Add("Business");
table.Rows.Add("Business");
table.Rows.Add("Fax");
table.Rows.Add("Fax");
table.Rows.Add("Fax");

//allow the grid to genetate its columns
this.gvNewOrder.MasterTemplate.AutoGenerateColumns = false;

//set the grid data source
this.gvNewOrder.DataSource = table;

//create the combo box column
GridViewComboBoxColumn comboColumn = new GridViewComboBoxColumn("Phone");

//set the column data source - the possible column values
comboColumn.DataSource = new String[] { "Mobile", "Business", "Fax" };
//set the FieldName - the column will retrieve the value from "Phone" column in the data table
comboColumn.FieldName = "Phone";
//add the column to the grid

gvNewOrder.Columns.Add(comboColumn);

//หรือ
private void LoadUnit()
{
    try
    {

        GridViewComboBoxColumn ComCol = (GridViewComboBoxColumn)dgvPRList.Columns["Unit"];
        ComCol.DataSource = null;
        List<string> DT = new List<string>();
        var Goods = (from a in GetData.SP_Req_3064_ITService_MasterUnit_ .Select( (1) select a).ToList();
        if (Goods.Count > 0)
        {
            Goods.Select(o => o.Name).Distinct().ToList().ForEach(o =>
            {
                DT.Add(o);
            });
        }
        ComCol.DataSource = DT;
    }
    catch (Exception ex) { MessageBox.Show(ex.Message); }
}
```
