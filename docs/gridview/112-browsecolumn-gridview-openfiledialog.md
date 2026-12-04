---
title: "BrowseColumn ใน GridView ตั้งค่า OpenFileDialog"
category: gridview
tags: ["BrowseColumn", "OpenFileDialog"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด"]
languages: ["csharp"]
source_rows: ["2.72"]
---

# BrowseColumn ใน GridView ตั้งค่า OpenFileDialog

Settigin openFileDialog
Browse filter เปิดไฟล์

```csharp
private void gvTransferEqu_CellClick(object sender, GridViewCellEventArgs e)
{
    try
    {
        Row = 0;
        Row = e.RowIndex;
        gvTransferEqu.EndEdit();
        if (gvTransferEqu.Columns["Picture"].Index == e.ColumnIndex)
        {
                OpenFileDialog openFileDialog1 = new OpenFileDialog();
                openFileDialog1.AddExtension = true;
                openFileDialog1.FileName = "";
                openFileDialog1.Filter = "AllPicture  JPEG (*.JPG,*.JPEG)|*.JPG|PNG (*.PNG)|*.PNG|GIF (*.GIF)|*.GIF|TIFF (*.TIF,*.TIFF)|*.TIF";
                if (openFileDialog1.ShowDialog() == DialogResult.OK)
                {
                    System.IO.FileInfo sizex = new System.IO.FileInfo(openFileDialog1.FileName);
                    if (!(sizex.Length > 1024857))
                    {
                        (gvTransferEqu.CurrentRow.Cells["Picture"].Value) = openFileDialog1.FileName;
                    }
                    else { MessageBox.Show("Size Limit 1 Mb"); }
                }
        }
    }
    catch (Exception ex) { MessageBox.Show(ex.Message); }
}
```
