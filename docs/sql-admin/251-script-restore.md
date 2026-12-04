---
title: "Script Restore หลายฐานข้อมูล"
category: sql-admin
tags: ["restore", "backup"]
aliases: ["แบ็คอัพ", "สำรองข้อมูล"]
languages: ["csharp", "sql"]
source_rows: ["3.97"]
---

# Script Restore หลายฐานข้อมูล

```csharp
สคลิป Restore ได้หลายตัว

sql server
```

```sql
scrip restore database sql

--USE [master]
--GO
RESTORE DATABASE DB_Sample1
FROM DISK = '\\YOUR_SERVER\test\ALL\DB_Sample1_backup_2020_02_24_181144_8174476.bak'

    RESTORE DATABASE DB_Sample2
FROM DISK = '\\YOUR_SERVER\test\ALL\DB_Sample2_backup_2020_02_24_181144_8174476.bak'

   RESTORE DATABASE DB_Main_Purchase_DEMO
FROM DISK = '\\YOUR_SERVER\test\ALL\DB_Main_Purchase_DEMO_backup_2020_02_24_181144_7082469.bak'
```
