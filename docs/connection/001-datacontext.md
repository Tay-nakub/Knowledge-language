---
title: "ประกาศ DataContext ไว้ส่วนหัวของหน้าโปรแกรม"
category: connection
tags: ["DataContext", "LINQ to SQL"]
aliases: ["form", "ฟอร์ม", "หน้าจอ", "window", "linq", "ลิงค์"]
languages: ["csharp"]
source_rows: ["0.3"]
---

# ประกาศ DataContext ไว้ส่วนหัวของหน้าโปรแกรม

```csharp
public DataClasses1DataContext GetData = new DataClasses1DataContext(TempClass.GetConnection());//connection database โดย Getค่าจากคลาสกลางชื่อ TempClass ชื่อ GetConnection
```
