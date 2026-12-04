---
title: "Open File Stream"
category: file
tags: ["FileStream", "stream"]
aliases: ["ไฟล์", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["3.46"]
---

# Open File Stream

สตรีม ไฟล์

```csharp
FileStream fs2 = null;
FileStream fs = new FileStream(FileOpen, FileMode.Open);
byte[] data = new byte[fs.Length];
fs.Read(data, 0, (int)fs.Length);

fs2.Read(data, 0, (int)fs.Length);
fs.Close();

System.Diagnostics.Process.Start(fs2.Name);
```
