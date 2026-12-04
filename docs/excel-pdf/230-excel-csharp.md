---
title: "ใส่รูปภาพลง Excel ด้วย C#"
category: excel-pdf
tags: ["excel", "image", "interop"]
aliases: ["export", "ส่งออก", "เอ็กเซล", "xlsx", "epplus"]
languages: ["csharp"]
source_rows: ["3.74"]
---

# ใส่รูปภาพลง Excel ด้วย C#

```csharp
Excel.Range oRange = (Excel.Range)mySheet.Cells[currentRow, 1];
mySheet.Shapes.AddPicture(Server.MapPath(imageFile),
Office.Core.MsoTriState.msoFalse,
Office.Core.MsoTriState.msoTrue,
(float)oRange.Left,
(float)oRange.Top,
width,
height);

ตัวอย่าง
Excel.Range oRange = (Excel.Range)Newworksheet.Cells[row + 2, 6];
Newworksheet.Shapes.AddPicture(System.AppDomain.CurrentDomain.BaseDirectory + "\\FILESERVER\\Sing_Locacontent.png",
                    Microsoft.Office.Core.MsoTriState.msoFalse,
                    Microsoft.Office.Core.MsoTriState.msoCTrue,
                    (float)oRange.Left,
                    (float)oRange.Top,
                    300,
                    100);

หรือ ตัวอย่างการใช้ EPPlus
using (var package = new ExcelPackage(new FileInfo(descfile)))
                          {
                              var ws_1 = package.Workbook.Worksheets[1];

                              Image acc_sign = Image.FromFile(System.AppDomain.CurrentDomain.BaseDirectory + "\\FILESERVER\\Sing_Locacontent.png");
                              ExcelPicture pic = ws_1.Drawings.AddPicture("Sample", acc_sign);
                              pic.SetPosition(row + 2, 0, 6, 0);
                              pic.SetSize(600, 180);

                              package.Save();
                          }
```
