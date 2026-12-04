---
title: "หา Path Desktop และสร้างโฟลเดอร์"
category: file
tags: ["Environment.GetFolderPath", "CreateDirectory"]
aliases: ["file", "ไฟล์", "folder", "โฟร์เดอร์", "part"]
languages: ["csharp"]
source_rows: ["3.38"]
---

# หา Path Desktop และสร้างโฟลเดอร์

สร้าง folder โฟร์เดอร์

```csharp
string filePath = Environment.GetFolderPath(Environment.SpecialFolder.Desktop);
filePath = filePath + @"\Error Log\";
string extension = ".log";
if (!Directory.Exists(filePath))
{
    Directory.CreateDirectory(filePath);
}
```
