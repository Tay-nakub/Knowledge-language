---
title: "คัดลอกไฟล์ (File.Copy) และตรวจโฟลเดอร์"
category: file
tags: ["File.Copy", "Directory.Exists"]
aliases: ["folder", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["2.69", "3.130"]
---

# คัดลอกไฟล์ (File.Copy) และตรวจโฟลเดอร์

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การใช้ File.Copy (ก๊อปปีข้อมูลจากที่หนึ่งไปที่หนึ่ง)

เช็คว่ามี Folder ไหม
เช็ค part

```csharp
                                                                System.IO.File.Delete(@"\\FILESERVER\FMS\System\AccAsset\" + txtIMG.Text);
GetData.sp_FixAsset_Pic_Add(txtAccCode.Text, "");
(การลบFile เก่าทิ้ง)

https://msdn.microsoft.com/en-us/library/9706cfs5(v=vs.110).aspx
```

![คัดลอกไฟล์ (File.Copy) และตรวจโฟลเดอร์](../../images/109-file-copy-1.png)

## Copy file

```csharp
#region แก้ไขใช้ App_Data\Temp  ปลอดภัย, ไม่มีปัญหา permission
string tempDir = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "App_Data", "Temp");
if (!Directory.Exists(tempDir))
{
    Directory.CreateDirectory(tempDir);
}

string descfile = Path.Combine(tempDir, "ReportSummaryInOut_V3.xlsx");
System.IO.File.Copy(sourcefile, descfile, true);
#endregion

#region เก่าใช้ GetTempPath IIS ใช้ user พิเศษ (เช่น IIS_IUSRS, NETWORK SERVICE) ซึ่งอาจ ไม่มีสิทธิ์เขียน Temp ของผู้ใช้

string descfile = Path.GetTempPath() + @"ReportSummaryInOut_V3.xlsx”;
if (!System.IO.Directory.Exists(Path.GetTempPath()))
{
    System.IO.Directory.CreateDirectory(Path.GetTempPath());
}
System.IO.File.Copy(sourcefile, descfile, true);

#endregion
```
