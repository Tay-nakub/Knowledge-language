---
title: "เปลี่ยนชื่อไฟล์รูปก่อนบันทึก"
category: file
tags: ["Path.GetExtension", "rename", "image"]
aliases: ["insert", "เพิ่ม", "add", "save", "file", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["1.5"]
---

# เปลี่ยนชื่อไฟล์รูปก่อนบันทึก

```csharp
FileName = "_" + GoodsNo + Path.GetExtension(FileName);
//กำหนด File name ::: _00001.jpg
Bitmap BitmapIMG = new Bitmap("Path ไฟล์ที่ต้องการจะ Upload (ต้นทาง ทั้ง Path พร้อมชื่อ)", new Size(150, 150));
BitmapIMG.Save("Path ที่ต้องการจะ Save  ปลายทาง พร้อมชื่อใหม่");
```
