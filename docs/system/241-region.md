---
title: "ซ่อนโค้ดด้วย #region"
category: system
tags: ["region", "visual studio"]
aliases: []
languages: ["csharp"]
source_rows: ["3.86"]
---

# ซ่อนโค้ดด้วย #region

```csharp
#region ชื่อที่แสดง

#endregion
-----------------------------------
ตัวอย่าง

#region Attach File
string Exten = Path.GetExtension(beAttachFile.Value);

if (mainClass.mainClass.TSt(beAttachFile.Value) != "" &&
    mainClass.mainClass.TSt(beAttachFile.Value) != mainClass.mainClass.TSt(lbDrawingFile_Old.Text)
    )
{
    string DWGFIle = mainClass.mainClass.GenerateNo(36, 2);
    DrawingFile = DWGFIle + Exten;
    if (!UploadFile(DrawingFile, mainClass.mainClass.TSt(beAttachFile.Value)))
    {
        MessageBox.Show("โปรดติดต่อแผนก IT");
        return;
    }
}
else
    DrawingFile = mainClass.mainClass.TSt(beAttachFile.Value);

#endregion
```
