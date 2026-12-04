---
title: "แปลงไฟล์ RPT เป็น PDF"
category: report
tags: ["crystal reports", "pdf", "export"]
aliases: ["ส่งออก", "excel", "เอ็กเซล", "xlsx", "epplus", "พีดีเอฟ", "report", "รายงาน", "crystal", "print", "ปริ้น", "พิมพ์", "file", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["3.87"]
---

# แปลงไฟล์ RPT เป็น PDF

แปลงไฟล์ rpt เป็น pdf

```csharp
private void Genarate_pdf()
{
    try
    {

        //-----ฟังก์ชั่น---การ convert rpt เป็น pdf------

        ////1. Set baseclass----------------
        ClassLibrary.BaseClass.ServerName = "YOUR_SERVER";
        ClassLibrary.BaseClass.DBName = "DB_FACTORY2";
        ClassLibrary.BaseClass.DBLogin = "***";
        ClassLibrary.BaseClass.DBPass = "***";
        //------------------------

        // 2. กำหนด value ที่จะส่งใน Report
        Dictionary<string, object> dict = new Dictionary<string, object>();
        dict.Add("@PONo", PONo);
        dict.Add("@Datex", DateTime.Now);

        ////////ประกาศการตัวแปลใน rpt
        //List<ClassLibrary.obj> value = new List<ClassLibrary.obj> {
        //    new ClassLibrary.obj { key = "@PONo", value = PONo },
        //    new ClassLibrary.obj { key = "@Datex", value = DateTime.Now },
        //        };

        // 3. ระบุไฟล์ที่มาของ Report และที่จุดเก็บ Report
        string PathFile_Out = "";// @"C:\Users\<user>\Desktop\PDFTest\" + PONo + ".pdf";
        PathFile_Out = Path.GetTempPath()+ PONo + ".pdf";

        string PathFile_In = AppDomain.CurrentDomain.BaseDirectory + "Report\\" + "ReportPO_TH.rpt";
        bool abc = ClassLibrary.BaseClass.Rpt_to_pdf(PathFile_In, PathFile_Out, dict);
        if (abc)
        {
            //System.Diagnostics.Process.Start(PathFile_Out);
            beAttachFilePO.Value = PathFile_Out;
        }
    }
    catch (Exception ex) { MessageBox.Show(ex.Message); }

}
```
