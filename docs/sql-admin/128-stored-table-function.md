---
title: "หา Stored / Table / Function ที่แก้ไขล่าสุด"
category: sql-admin
tags: ["modify_date", "last update", "stored procedure"]
aliases: ["sp", "สโต", "สโตร์", "datetime", "date", "วันที่", "วันเดือนปี", "เวลา", "time", "timespan", "update", "อัพเดต", "filter", "ฟิวเตอร์", "กรอง", "search", "ค้นหา", "find"]
languages: ["csharp", "sql"]
source_rows: ["2.88", "2.89", "3.21"]
---

# หา Stored / Table / Function ที่แก้ไขล่าสุด

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## แก้ไข สโตล่าสุด

Sql server

เช็คสโตแก้ไขล่าสุด
Store

```sql
declare @DBname varchar(100) = 'DB_Main_Phase3'

declare @sql varchar(255)
select @sql = 'SELECT name, create_date, modify_date ,[type] , [type_desc] FROM '+ @DBname +'.sys.objects WHERE type in (''P'',''U'',''FN'',''TF'') ORDER BY '+ @DBname +'.sys.objects.modify_date DESC'
EXEC sp_sqlexec @Sql
```

## Find คำสั่งเช็ค ว่า table ไหน แก้ไขล่าสุด sql

```csharp
หาว่า table ไหน insert ล่าสุด หรือ update ล่าสุด
```

```sql
SELECT OBJECT_NAME(OBJECT_ID) AS DatabaseName, last_user_update as lastUpdate,*
FROM sys.dm_db_index_usage_stats
WHERE database_id =DB_ID( 'DB_ITAsset')
order by lastUpdate desc
```

## Sql server คำสั่งการค้นหา Find

ว่า table หรือ function ไหนแก้ไขล่าสุด

```sql
--Stored
SELECT *
FROM sys.procedures
order by [modify_date] desc

--Function
SELECT *
FROM sys.objects
WHERE type IN ('FN', 'IF', 'TF')
order by [modify_date] desc
```
