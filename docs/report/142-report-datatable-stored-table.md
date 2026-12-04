---
title: "Report จาก DataTable + Stored ไม่ต้องสร้าง Table"
category: report
tags: ["report", "DataTable", "crystal reports"]
aliases: ["stored procedure", "sp", "สโต", "สโตร์", "รายงาน", "crystal", "rpt", "print", "ปริ้น", "พิมพ์", "data table", "datable"]
languages: ["csharp"]
source_rows: ["2.106"]
---

# Report จาก DataTable + Stored ไม่ต้องสร้าง Table

การใช้ Class Report ของทีม โดยใช้ Datatable ไม่ต้องสร้าง Table แค่ใช้ Stored เพื่อใส่ค่าตอนสร้าง Crystal Report

ตัวอย่างอยู่ใน Project Drawing Record

```csharp
string Path = @"C:\Program Files\FMS\ExProgram\2015.1.331.40\Report\Re_DrawingListOfRecord.rpt";
//BaseClass.rptNull = BaseClass.CryStal_pdf(DT, Path);
//MessageBox.Show(BaseClass.rptNull.ToString());
//ConfigurationManager.ConnectionStrings["DB_FMS_TEST2ConnectionString"].ConnectionString;
Report open = new Report("DataTable", this.Name, BaseClass.CryStal_pdf(DT, Path));
open.Show();
```
