---
title: "เปลี่ยนชื่อไฟล์ (File.Move)"
category: file
tags: ["File.Move", "rename"]
aliases: ["folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["3.23"]
---

# เปลี่ยนชื่อไฟล์ (File.Move)

System.IO.File.Move

```csharp
                                                                var sourcePath = @"C:\folder\oldname.txt";
var newName = "newname.txt";
var directory = Path.GetDirectoryName(sourcePath);
var destinationPath = Path.Combine(directory, newName);
File.Move(sourcePath, destinationPath);

if (File.Exists("newfilename"))
{
    System.IO.File.Delete("newfilename");
}

System.IO.File.Move("oldfilename", "newfilename");

if (System.IO.File.Exists(newFile)) System.IO.File.Delete(newFile);
System.IO.File.Move(oldFile, newFile);

--Rename
FileInfo file = new FileInfo("c:\test.txt");
file.Rename("test2.txt");

--Copy and Delete
if (File.Exists(oldName))
{
    File.Copy(oldName, newName, true);
    File.Delete(oldName);
}
```
