---
title: "ขยับแถวขึ้น/ลงใน GridView"
category: gridview
tags: ["move row", "row index"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "row", "บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["3.1", "3.2"]
---

# ขยับแถวขึ้น/ลงใน GridView

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การขยับ ขึ้นลง Row index gridview

```csharp
//ขยับขึ้น
private void btnDown_Click(object sender, EventArgs e)
{
    try
    {
        radGridView2.EndEdit();
        if (radGridView2.Rows.Count < 1 || radGridView2.CurrentRow.Index < 0)
            return;
        GridViewRowInfo dgvRow = radGridView2.CurrentRow;
        radGridView2.Rows.Move(dgvRow.Index, dgvRow.Index +1);
        dbclass.SetRowNo1(radGridView2);

        //GridViewRowInfo dgvRowTemp = dgvData.Rows.NewRow();
        //dgvRow.Cells.Cast<GridViewCellInfo>().ToList().ForEach(o =>
        //{
        //    dgvRowTemp.Cells[o.ColumnInfo.Index].Value = dgvRow.Cells[o.ColumnInfo.Index].Value;
        //});
        //dgvData.Rows.Insert(dgvRow.Index + 2, dgvRowTemp);
        //dgvData.Rows.Remove(dgvRow);
    }
    catch (Exception ex) { dbclass.Warning(ex.Message);
    LoadALL();
        //dbclass.Add_Errorlog(ex.ToString(), "frm_MasterTimeLine");
    }
}

//ขยับลง
private void btnUp_Click(object sender, EventArgs e)
{
    try
    {
        radGridView2.EndEdit();

        //-------------------
        if (radGridView2.Rows.Count < 1 || radGridView2.CurrentRow.Index < 0)
            return;
        GridViewRowInfo dgvRow1 = radGridView2.CurrentRow;
        if (dgvRow1.Index.Equals(0))
            dbclass.Warning("Index must be within the bounds of the List. \n Parameter name : index");
        else
            radGridView2.Rows.Move(dgvRow1.Index, dgvRow1.Index - 1);
        dbclass.SetRowNo1(radGridView2);
        //GridViewRowInfo dgvRowTemp1 = radGridView1.Rows.NewRow();
        //dgvRow1.Cells.Cast<GridViewCellInfo>().ToList().ForEach(o =>
        //{
        //    dgvRowTemp1.Cells[o.ColumnInfo.Index].Value = dgvRow1.Cells[o.ColumnInfo.Index].Value;
        //});

        //int a = dgvRow1.Index;
        //int b = dgvRow1.Index-1;
        //radGridView1.Rows.Insert(dgvRow1.Index - 1, dgvRowTemp1);
        //radGridView1.Rows.Remove(dgvRow1);

        //--------------

    }
    catch (Exception ex) { dbclass.Warning(ex.Message);
    LoadALL();
        //dbclass.getDb.A00_ErrorLog("frm_MasterTimeLine", ex.ToString(), ConnectDB.ConnectDB.user);
    }

}
```

## การขยับ ขึ้นลง Row index gridview

```csharp
public enum SNSDataTableMoveRow
{
    Up,
    Down
}
public int MoveRow(DataRow rowx, SNSDataTableMoveRow direction)
{
    DataRow oldRow = rowx;
    DataRow newRow = dt2.NewRow();

    newRow.ItemArray = oldRow.ItemArray;

    int oldRowIndex = dt2.Rows.IndexOf(rowx);

    if (direction == SNSDataTableMoveRow.Down)
    {
        int newRowIndex = oldRowIndex + 1;

        if (oldRowIndex < (dt2.Rows.Count))
        {
            dt2.Rows.Remove(oldRow);
            dt2.Rows.InsertAt(newRow, newRowIndex);
            // Row = +1;
            return dt2.Rows.IndexOf(newRow);
        }
    }

    if (direction == SNSDataTableMoveRow.Up)
    {
        int newRowIndex = oldRowIndex - 1;

        if (oldRowIndex > 0)
        {
            dt2.Rows.Remove(oldRow);
            dt2.Rows.InsertAt(newRow, newRowIndex);
            // Row = -1;
            return dt2.Rows.IndexOf(newRow);
        }
    }

    dgvGroupProcess.DataSource = dt2;
    foreach (GridViewRowInfo rd in dgvGroupProcess.Rows)//datagridview save ที่ละแถว
    {
        rd.Cells["dgvSeq"].Value = rd.Index + 1;
    }

    return 0;
}
int Row = -1;
private void btnUp_Click(object sender, EventArgs e)
{
    try
    {
        this.Cursor = Cursors.WaitCursor;
        int r = Row;
        if (r > 0)
        {
            MoveRow(dt2.Rows[Row], SNSDataTableMoveRow.Up);
            Row = r - 1;
            dgvGroupProcess.DataSource = dt2;
        }
    }
    catch (Exception ex) { MessageBox.Show(ex.Message); }
    this.Cursor = Cursors.Default;

}

private void btnDown_Click(object sender, EventArgs e)
{
    try
    {
        this.Cursor = Cursors.WaitCursor;
        int r = Row;
        if (r < (dt2.Rows.Count - 1))
        {
            MoveRow(dt2.Rows[Row], SNSDataTableMoveRow.Down);
            //CallRow();
            Row = r + 1;

        }

    }
    catch (Exception ex) { MessageBox.Show(ex.Message); }
    this.Cursor = Cursors.Default;
}
```
