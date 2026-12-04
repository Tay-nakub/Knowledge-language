---
title: "ลบไฟล์ (File.Delete)"
category: file
tags: ["File.Delete"]
aliases: ["remove", "truncate", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["3.37"]
---

# ลบไฟล์ (File.Delete)

ลบไฟล์

```csharp
try // delete
{
    //File.Delete(Path.GetTempPath());
    string sourceDir = Path.GetTempPath();
    string[] List = Directory.GetFiles(sourceDir, "*.xlsx");
    foreach (string f in List)
    {
        if (f.Length >= 50)
        {
            string temp = Right1(f, 51);
            if (temp.Length >= 32)
            {
                string temp2 = temp.Substring(0, 32);
                if (temp2.Equals("Products_Sourcing_Excel_sendmail"))
                    File.Delete(f);
            }
        }
    }
}
catch { }
```
