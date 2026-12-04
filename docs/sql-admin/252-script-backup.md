---
title: "Script Backup หลายฐานข้อมูล / หลายไฟล์"
category: sql-admin
tags: ["backup"]
aliases: ["file", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part", "แบ็คอัพ", "สำรองข้อมูล", "restore"]
languages: ["csharp", "sql"]
source_rows: ["3.98", "3.99"]
---

# Script Backup หลายฐานข้อมูล / หลายไฟล์

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## scrip Backup database sql

```csharp
สคลิป backup ได้หลายตัว

sql server
```

```sql
BACKUP DATABASE DB_Main_Purchase_DEMO
TO DISK = '\\YOUR_SERVER\test\TestBackup\DB_Main_Purchase_DEMO.BAK'

BACKUP DATABASE DB_Sample1
TO DISK = '\\YOUR_SERVER\test\TestBackup\DB_Sample1.BAK'

BACKUP DATABASE DB_Sample2
TO DISK = '\\YOUR_SERVER\test\TestBackup\DB_Sample2.BAK'

หรือการเพิ่ม WITH START เพื่อแสดง เปอร์เซ็น
Create a full SQL Server backup with progress stats
This command creates a full backup and also displays the progress of the backup.  The default is to show progress after every 10%.

BACKUP DATABASE DB_Main_Purchase_DEMO
TO DISK = '\\YOUR_SERVER\test\TestBackup\DB_Main_Purchase_DEMO.BAK'
WITH STATS

BACKUP DATABASE DB_Sample1
TO DISK = '\\YOUR_SERVER\test\TestBackup\DB_Sample1.BAK'
WITH STATS

BACKUP DATABASE DB_Sample2
TO DISK = '\\YOUR_SERVER\test\TestBackup\DB_Sample2.BAK'
WITH STATS
```

## Create a full SQL Server backup to multiple disk files

```csharp
This command uses the "DISK" option multiple times to write the backup to three equally sized smaller files instead of one large file.
```

```sql
https://www.mssqltips.com/sqlservertutorial/20/sql-server-backup-database-command/

BACKUP DATABASE AdventureWorks
TO DISK = 'C:\AdventureWorks_1.BAK',
DISK = 'D:\AdventureWorks_2.BAK',
DISK = 'E:\AdventureWorks_3.BAK'
GO
```
