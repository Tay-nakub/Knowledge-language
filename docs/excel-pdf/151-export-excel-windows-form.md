---
title: "Export Excel จาก Windows Form"
category: excel-pdf
tags: ["export", "excel", "interop"]
aliases: ["ส่งออก", "เอ็กเซล", "xlsx", "epplus", "ฟอร์ม", "หน้าโปรแกรม", "หน้าจอ"]
languages: ["csharp"]
source_rows: ["2.116", "2.117"]
---

# Export Excel จาก Windows Form

```csharp
try
{
    this.Cursor = Cursors.WaitCursor;

    if (dataGridView1.Rows.Count > 0)
    {
        ExportToExcel(dataGridView1, "Search Receive.xls");
    }
}
catch (Exception ex) { MessageBox.Show(ex.Message); }
finally { this.Cursor = Cursors.Default; }

--------------------------------------------------------------

public static void ExportToExcel(DataGridView obj, string FileName)
{
    try
    {
        object missing = System.Reflection.Missing.Value;

        try
        {
            File.Delete(Path.GetTempPath() + FileName);
            File.Copy(AppDomain.CurrentDomain.BaseDirectory+"BookTemplate_1.xls", Path.GetTempPath() + FileName);
        }
        catch { }
        Excel.Application excelApp = new Excel.Application();
        //Excel.Workbook excelBook = excelApp.Workbooks.Add(missing);
        Excel.Workbook excelBook = excelApp.Workbooks.Open(Path.GetTempPath() + FileName);
        Excel._Worksheet excelWorksheet = (Excel._Worksheet)excelBook.Worksheets.get_Item(1);

        // Unlike the Word demo, we'll make the spreadsheet visible so you can see
        // the data being entered.

        int i = 1;
        for (int col = 0; col < obj.Columns.Count; col++)
        {
            excelWorksheet.Cells[1, col + 1] = Convert.ToString(obj.Columns[col].HeaderText);
        }
        excelWorksheet.get_Range("A1", GetExcelColumnName(obj.Columns.Count) + "1").Font.Bold = true;
        excelWorksheet.get_Range("A1", GetExcelColumnName(obj.Columns.Count) + "1").Font.Color = System.Drawing.Color.Blue;
        //excelWorksheet.get_Range("A1", GetExcelColumnName(obj.Columns.Count) + "1").AutoFilter();
        //excelWorksheet.get_Range("A:1", "CZ1").EntireColumn.AutoFit();
        //excelWorksheet.get_Range("A:A", "CZ:CZ").VerticalAlignment = Excel.XlVAlign.xlVAlignCenter;
        foreach (DataGridViewRow dr in obj.Rows)
        {
            for (int j = 0; j < dr.Cells.Count; j++)
            {
                excelWorksheet.Cells[i + 1, j + 1] = Convert.ToString(dr.Cells[j].Value);
            }
            i += 1;
        }
        excelWorksheet.get_Range("A1", GetExcelColumnName(obj.Columns.Count) + "1").EntireColumn.AutoFit();
        //excelWorksheet.get_Range("A1", "DZ1").EntireColumn.AutoFilter();
        excelApp.Visible = true;
    }
    catch (Exception ex) { ErrorAdd("ExportToExcel", ex.ToString(), "MainClass.cs",ConnectUser.User); }

}
```

```csharp
try
{   // Open the text file using a stream reader.
    using (StreamReader sr = new StreamReader("TestFile.txt"))
    {
    // Read the stream to a string, and write the string to the console.
        String line = sr.ReadToEnd();
        Console.WriteLine(line);
    }
}
catch (Exception e)
{
    Console.WriteLine("The file could not be read:");
    Console.WriteLine(e.Message);
}
```

![Export Excel จาก Windows Form](../../images/151-export-excel-windows-form-1.png)
