---
title: "ใส่เลขลำดับบรรทัดใน GridView"
category: gridview
tags: ["RowPrePaint", "running number", "เลขบรรทัด"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "row", "แถว", "บันทัด", "run number", "row_number", "ลำดับที่"]
languages: ["csharp"]
source_rows: ["2.13"]
---

# ใส่เลขลำดับบรรทัดใน GridView

บันทัด
บรรทัด

```csharp
ใช้ Row_prepaint
private void dgvEQU_RowPrePaint(object sender, DataGridViewRowPrePaintEventArgs e)
{
    try
    {
        dgvEQU.Rows[e.RowIndex].Cells["dgvNo"].Value = e.RowIndex + 1;
    }
    catch { }
}

หรือ
dgvData.TableElement.RowHeaderColumnWidth = 60;  //กำหนดความกว้างคอลัม

private void MasterTemplate_ViewCellFormatting(object sender, CellFormattingEventArgs e)
{
    if (e.CellElement is GridRowHeaderCellElement && e.Row is GridViewDataRowInfo)
    {
        e.CellElement.Text = (e.CellElement.RowIndex + 1).ToString();
        e.CellElement.TextImageRelation = TextImageRelation.ImageBeforeText;
    }
    else
    {
        e.CellElement.ResetValue(LightVisualElement.TextImageRelationProperty, ValueResetFlags.Local);
    }
}
หรือ
private void LoadDefault()
      {
#region
          dgvData.ShowRowHeaderColumn = true; //ตั้งค่าให้ show row column เพื่อทำลำดับ No
          dgvData.TableElement.RowHeaderColumnWidth = 40;  //กำหนดความกว้างคอลัม
          this.dgvData.ViewCellFormatting += new Telerik.WinControls.UI.CellFormattingEventHandler(this.dgvData_ViewCellFormatting);

          #endregion
}

private void dgvData_ViewCellFormatting(object sender, CellFormattingEventArgs e)
{
    if (e.CellElement is GridRowHeaderCellElement && e.Row is GridViewDataRowInfo)
    {
        e.CellElement.Text = (e.CellElement.RowIndex + 1).ToString();
        e.CellElement.TextImageRelation = TextImageRelation.ImageBeforeText;
    }
    else
    {
        e.CellElement.ResetValue(LightVisualElement.TextImageRelationProperty, ValueResetFlags.Local);
    }

    //BaseClass.SetRowNo_RowColumns(sender, e);
}

----------------------------------------------
int i = 1;
dvCutoff.Rows.Cast<GridViewRowInfo>().ToList().ForEach(a => { a.Cells["No"].Value = i; i++; });

เขียนเป็น function
private int Add_Row_Number()
{
int i = 1;
dvCutoff.Rows.Cast<GridViewRowInfo>().ToList().ForEach(a => { a.Cells["No"].Value = i; i++; });
return i;
}
------------------------------------
int i = 1;
dgvData.ChildRows.Where(o => o.IsVisible).ToList().ForEach(b => { b.Cells["dgvNo"].Value = i; i++; });

----------------------------------

แบบจะไม่นับค่าที่ซ่อน
i = 1;
gvComputerAsset.ChildRows.Where(o => o.IsVisible).ToList().ForEach(b => { b.Cells["No"].Value = i; i++; });
```
