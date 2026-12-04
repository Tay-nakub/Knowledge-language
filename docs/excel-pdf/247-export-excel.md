---
title: "Export ข้อมูลเป็น Excel โดยไม่ต้องมีไฟล์ต้นแบบ"
category: excel-pdf
tags: ["export", "excel"]
aliases: ["ส่งออก", "เอ็กเซล", "xlsx", "epplus", "file", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["3.93"]
---

# Export ข้อมูลเป็น Excel โดยไม่ต้องมีไฟล์ต้นแบบ

แบบไม่ต้องสร้างไฟลื excel มารอ

```csharp
public void Export()
{
    string pathFile = Path.Combine(Path.GetTempPath(), $"{Path.GetTempFileName()}.xlsx" );
    int row = 1;
    Excel.Workbook MyBook = null;
    Excel.Application MyApp = null;
    Excel.Worksheet MySheet = null;

    MyApp = new Excel.Application();
    MyApp.Visible = false;
    // New
    MyBook = MyApp.Workbooks.Add();
    MySheet = (Excel.Worksheet)MyBook.Sheets[1];

    // START Header
    ColumnHeader("Team", MySheet, MySheet.Cells[1, 1], MySheet.Cells[2, 1]);
    ColumnHeader("No.", MySheet, MySheet.Cells[1, 2], MySheet.Cells[2, 2]);
    ColumnHeader("QR Code", MySheet, MySheet.Cells[1, 3], MySheet.Cells[2, 3]);
    ColumnHeader("Name", MySheet, MySheet.Cells[1, 4], MySheet.Cells[2, 4]);
    ColumnHeader("Nick Name", MySheet, MySheet.Cells[1, 5], MySheet.Cells[2, 5]);
    ColumnHeader("Dept.", MySheet, MySheet.Cells[1, 6], MySheet.Cells[2, 6]);
    ColumnHeader(_year, MySheet, MySheet.Cells[1, 7], MySheet.Cells[1, 7 + 11]);
    ColumnHeader("Number of paticipnts", MySheet, MySheet.Cells[1, 19], MySheet.Cells[2, 19]);
    ColumnHeader("Boss Meeting Date", MySheet, MySheet.Cells[1, 20], MySheet.Cells[2, 20]);

    DateTime dt = new DateTime(2017, 1, 1);
    while (dt.Year == 2017)
    {
        Excel.Range rangeMonth = MySheet.Range[MySheet.Cells[2, 7 + dt.Month - 1], MySheet.Cells[2, 7 + dt.Month - 1]];
        rangeMonth.Value = dt.ToString("MMM");
        rangeMonth.Borders.LineStyle = Excel.XlLineStyle.xlContinuous;
        dt = dt.AddMonths(1);
    }
    // END Header
    float g = 29;
    row = 3;
    foreach (var team in List)
    {
        if (g != 29)
        {
            g += float.Parse("28.5");
        }
        // Column Team
        Excel.Range rangeTeamData = MySheet.Range[MySheet.Cells[row, 1], MySheet.Cells[row + team.Value.Count - 1, 1]];
        rangeTeamData.Merge();
        rangeTeamData.Value = team.Key;
        rangeTeamData.Orientation = 90;
        rangeTeamData.HorizontalAlignment = Excel.XlHAlign.xlHAlignCenter;
        rangeTeamData.VerticalAlignment = Excel.XlVAlign.xlVAlignCenter;

        Excel.Range rangeBorder = MySheet.Range[MySheet.Cells[row, 1], MySheet.Cells[row + team.Value.Count - 1, 5 + 15]];
        rangeBorder.Borders.LineStyle = Excel.XlLineStyle.xlContinuous;
        rangeBorder.RowHeight = 45;

        int i = 0;

        Dictionary<int, int> countMonth = new Dictionary<int, int>();
        foreach (var emp in team.Value)
        {
            i++;
            ((Excel.Range)MySheet.Cells[row, 2]).Value = i;
            ((Excel.Range)MySheet.Cells[row, 3]).NumberFormat = "@";
            ((Excel.Range)MySheet.Cells[row, 3]).Value = emp.ID_EMP.ToString();
            ((Excel.Range)MySheet.Cells[row, 4]).Value = emp.User_Name;
            ((Excel.Range)MySheet.Cells[row, 5]).Value = $"{emp.NickName}";
            ((Excel.Range)MySheet.Cells[row, 6]).Value = emp.Department;
            ((Excel.Range)MySheet.Cells[row, 2]).HorizontalAlignment = Excel.XlHAlign.xlHAlignCenter;
            ((Excel.Range)MySheet.Cells[row, 3]).HorizontalAlignment = Excel.XlHAlign.xlHAlignCenter;
            ((Excel.Range)MySheet.Cells[row]).VerticalAlignment = Excel.XlVAlign.xlVAlignCenter;
            ((Excel.Range)MySheet.Cells[row, 4]).HorizontalAlignment = Excel.XlHAlign.xlHAlignLeft;

            Zen.Barcode.CodeQrBarcodeDraw qr_code = Zen.Barcode.BarcodeDrawFactory.CodeQr;
            Image d = qr_code.Draw(emp.ID_EMP, 5);
            string FilePath = Application.StartupPath + "\\FILESERVER\\test2.jpg";
            d.Save(FilePath, ImageFormat.Jpeg);
            MySheet.Shapes.AddPicture(FilePath, Microsoft.Office.Core.MsoTriState.msoFalse, Microsoft.Office.Core.MsoTriState.msoCTrue, 118, g, 28, 28);

            int count = 0;
            foreach (var month in emp.Months)
            {
                Excel.Range rangeAssign = MySheet.Cells[row, 7 + month.Key - 1];
                rangeAssign.Font.Name = "Wingdings 2";
                var ch = (char)((int)month.Value.Status);
                if (ch == 153 || ch == 85)
                {
                    if (!countMonth.ContainsKey(month.Key))
                        countMonth.Add(month.Key, 0);
                    countMonth[month.Key]++;
                    count++;
                }
                rangeAssign.Value = ch.ToString();
            }

            ((Excel.Range)MySheet.Cells[row, 19]).Value = count;

            g = g + 28 + 17;
            row++;
        }
        Excel.Range rangefooter = MySheet.Range[MySheet.Cells[row, 2], MySheet.Cells[row, 6]];
        rangefooter.HorizontalAlignment = Excel.XlHAlign.xlHAlignCenter;
        rangefooter.Merge();
        rangefooter.Value = "Monthly number of participants";
        rangefooter.Borders.LineStyle = Excel.XlLineStyle.xlContinuous;
        for (int m = 0; m < 12; m++)
        {
            ((Excel.Range)MySheet.Cells[row, 7 + m]).Value = 0;
            ((Excel.Range)MySheet.Cells[row, 7 + m]).Borders.LineStyle = Excel.XlLineStyle.xlContinuous;
        }
        foreach (var month in countMonth)
        {
            ((Excel.Range)MySheet.Cells[row, 7 + month.Key - 1]).Value = month.Value;
        }

        row += 2;
    }
    ((Excel.Range)MySheet.Cells[++row, 3]).Value = ((char)((int)StatusAttendance.Attended)).ToString();
    ((Excel.Range)MySheet.Cells[row, 4]).Value = "Attended";
    Excel.Range rangeRemark = MySheet.Cells[row, 3];
    rangeRemark.Font.Name = "Wingdings 2";

    ((Excel.Range)MySheet.Cells[++row, 3]).Value = ((char)((int)StatusAttendance.NotAttendedWithMemo)).ToString();
    ((Excel.Range)MySheet.Cells[row, 4]).Value = "Not attended with Memo";
    rangeRemark = MySheet.Cells[row, 3];
    rangeRemark.Font.Name = "Wingdings 2";

    ((Excel.Range)MySheet.Cells[++row, 3]).Value = ((char)((int)StatusAttendance.NotAttendedWithOutMemo)).ToString();
    ((Excel.Range)MySheet.Cells[row, 4]).Value = "Not attended without Memo";
    rangeRemark = MySheet.Cells[row, 3];
    rangeRemark.Font.Name = "Wingdings 2";

    MySheet.Columns.AutoFit();
    // Save
    MyBook.SaveAs(pathFile);
    MyBook.Close();
    Process.Start(pathFile);
}
```
