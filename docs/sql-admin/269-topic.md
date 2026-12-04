---
title: "ดูชื่อและขนาดของฐานข้อมูล"
category: sql-admin
tags: ["database size", "DB_NAME"]
aliases: []
languages: ["sql"]
source_rows: ["3.116", "3.117"]
---

# ดูชื่อและขนาดของฐานข้อมูล

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Get size database

ชื่อและขนาดฐานข้อมูล

SELECT
DB_NAME (database_id) as [Database Name],
name as [Database File Name],
[Type] = CASE WHEN Type_Desc = 'ROWS' THEN 'Data File(s)'
        WHEN Type_Desc = 'LOG'  THEN 'Log File(s)'
        ELSE Type_Desc END,
size*8/1024 as 'Size (MB)',
physical_name as [Database_File_Location]
FROM sys.master_files
ORDER BY 1,3

![ดูชื่อและขนาดของฐานข้อมูล](../../images/269-topic-1.png)

## Get database name

ชื่อฐานข้อมูล
ดึงชื่อ

```sql
  SELECT database_id,DB_NAME(database_id) AS [Database]
FROM sys.databases;
```

![ดูชื่อและขนาดของฐานข้อมูล](../../images/269-topic-2.png)
