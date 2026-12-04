---
title: "Import ไฟล์ Excel ด้วย EPPlus"
category: excel-pdf
tags: ["EPPlus", "import", "excel"]
aliases: ["export", "ส่งออก", "เอ็กเซล", "xlsx", "file", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["3.76"]
---

# Import ไฟล์ Excel ด้วย EPPlus

```csharp
openFileDialog1.AddExtension = true;
openFileDialog1.FileName = "";
openFileDialog1.Filter = "xlsx File (*.xlsx)|*.xlsx";
if (openFileDialog1.ShowDialog() == DialogResult.OK)
{
FileInfo excel = new FileInfo(openFileDialog1.FileName);
using (var package = new ExcelPackage(excel))
{
    var workbook = package.Workbook;
    var worksheet = workbook.Worksheets.First();

    var rowCnt = worksheet.Dimension.End.Row;//หาจำนวน Row
    var colCnt = worksheet.Dimension.End.Column + 1;//หาจำนวนคอลัมน์

    for (int i = 2; i <= totalRows; i++)
    {
        progressBar2.Value = icount + 1;
        icount = icount + 1;
        progressBar2.PerformStep();

        if (worksheet.Cells[i, 1].Text.ToString() != "")
        {
            Sheet4 += 1;

            GetDataSystem1(Convert.ToString(worksheet.Cells[i, 1].Value) //Convert.ToString(strArray[0])  //ITEMNO
          , Convert.ToString(worksheet.Cells[i, 2].Value)//Convert.ToString(strArray[1])//BOMNO
          , Convert.ToString(worksheet.Cells[i, 3].Value)//Convert.ToString(strArray[2])//REMARK
          , Convert.ToString(worksheet.Cells[i, 4].Value)//Convert.ToString(strArray[3])//FIXEDCOST
          , Convert.ToString(worksheet.Cells[i, 5].Value)//Convert.ToString(strArray[4])//BUILDQTY
          , Convert.ToString(worksheet.Cells[i, 6].Value)//Convert.ToString(strArray[5])//UNIT
          , Convert.ToString(worksheet.Cells[i, 7].Value)//Convert.ToString(strArray[6])//VARBLCOST
          , Convert.ToString(worksheet.Cells[i, 8].Value)//Convert.ToString(strArray[7])//DESC
          , Convert.ToString(worksheet.Cells[i, 9].Value)//Convert.ToString(strArray[8])//STARTDATE
          , Convert.ToString(worksheet.Cells[i, 10].Value)//Convert.ToString(strArray[9])//ENDDATE
          , Convert.ToString(worksheet.Cells[i, 11].Value)//Convert.ToString(strArray[10])//INACTIVE
          , Convert.ToString(worksheet.Cells[i, 12].Value)//Convert.ToString(strArray[11])//DATEINACTV
          , Convert.ToString(worksheet.Cells[i, 13].Value)//Convert.ToString(strArray[12])//FMTITEMNO
          , Convert.ToString(worksheet.Cells[i, 14].Value)//Convert.ToString(strArray[13])//ITEMDESC
          , Convert.ToString(worksheet.Cells[i, 15].Value)//Convert.ToString(strArray[14])//BOMNO2
          , Convert.ToString(worksheet.Cells[i, 16].Value)//Convert.ToString(strArray[15])//CHECKITEM
          , Convert.ToString(worksheet.Cells[i, 17].Value)//Convert.ToString(strArray[16])//LOOPCHECK
          , Convert.ToString(worksheet.Cells[i, 18].Value)//Convert.ToString(strArray[17])//DEFAULT
          );
        }
        else if (Convert.ToString(worksheet.Cells[i, 1].Value).Equals(""))
            break;
    }
}
}
```
