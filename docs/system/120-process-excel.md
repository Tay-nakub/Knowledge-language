---
title: "ปิด Process ของ Excel ที่ค้าง"
category: system
tags: ["kill process", "excel", "Marshal", "task manager"]
aliases: ["export", "ส่งออก", "เอ็กเซล", "xlsx", "epplus", "kill", "end task"]
languages: ["csharp"]
source_rows: ["2.80", "3.36", "3.81"]
---

# ปิด Process ของ Excel ที่ค้าง

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## คำสั่ง Clear Process ทิ้ง

```csharp
Marshal.FinalReleaseComObject(excelWorksheet);
สีฟ้า คือ ตัวที่จะ Clear
```

## Kill excel in Process

Task manager

```csharp
private Boolean checkexcel()
{
    try
    {
        Process[] prs = Process.GetProcesses();
        foreach (Process pr in prs)
        {
            if (pr.ProcessName == "EXCEL")
            {
                //MessageBox.Show(pr.ProcessName);
                pr.Kill();
                return true;
            }
        }
    }
    catch { }
    return false;
}
```

## End task ใน task manager

```csharp
//ไว้สำหรับไม่ยอมตัด Process backend
try
{
    System.Diagnostics.Process[] process = System.Diagnostics.Process.GetProcessesByName("Excel");
    foreach (System.Diagnostics.Process p in process)
    {
        if (!string.IsNullOrEmpty(p.ProcessName))
        {
            try
            {
               if(p.MainWindowTitle=="")
                    p.Kill();
            }
            catch { }
        }
    }
}
catch { }
```
