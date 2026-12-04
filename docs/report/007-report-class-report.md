---
title: "เรียกใช้ Report จาก Class Report กลาง"
category: report
tags: ["report", "ClassReport", "Dictionary"]
aliases: ["รายงาน", "crystal", "rpt", "print", "ปริ้น", "พิมพ์"]
languages: ["csharp"]
source_rows: ["0.9"]
---

# เรียกใช้ Report จาก Class Report กลาง

หลักการคือต้องไปเอา Report ของทีมไปใส่ใน file debug เช่น  D:\IT_Asset\IT_Asset\IT_Asset\bin\Debug

```csharp
try
{
    ReportMaster.ClassReport.SetConnection("YOUR_SERVER", "DB_ITAsset", "YOUR_USER", "***");
    Dictionary<string, object> Value = new Dictionary<string, object>();
    Value.Add("@ITAsset", "");
    Value.Add("@AccAsset", "");
    Value.Add("@ID", 0);
    Value.Add("@EMPID", "");
    Value.Add("@Dept", "");
    Value.Add("@Type", "");
    Value.Add("@Date", DateTime.Now);
    string Path = @"D:\IT_Asset\IT_Asset\IT_Asset\Template\Computer and Equipment Asset List.rpt";
    ReportMaster.Report Rp = new ReportMaster.Report(Path, "Computer Asset", Value);
    Rp.ShowDialog();
}
catch (Exception ex)
{
    GetData.SP_1022_ErrorAdd(this.Name, "toolStripButton3_Click", ex.ToString(), System.Environment.MachineName, System.Environment.UserName);
}
```
