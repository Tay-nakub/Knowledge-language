---
title: "ค้นหาคำใน Stored / Function ทุกฐานข้อมูล"
category: sql-admin
tags: ["find", "search", "stored procedure"]
aliases: ["sp", "สโต", "สโตร์", "filter", "ฟิวเตอร์", "กรอง"]
languages: ["sql"]
source_rows: ["3.19"]
---

# ค้นหาคำใน Stored / Function ทุกฐานข้อมูล

Find

```sql
----การค้นหาทุกฐานข้อมูล database ของ Stored and function

-- ขั้นแรก: สร้างคำสั่ง SQL เพื่อตรวจสอบในทุกฐานข้อมูล
DECLARE @SearchString NVARCHAR(100) = 'tb_MasterCar'
DECLARE @SQL NVARCHAR(MAX) = ''

-- ดึงชื่อฐานข้อมูลทั้งหมด
SELECT @SQL = @SQL + '
USE [' + name + '];
SELECT ''' + name + ''' AS [Database], OBJECT_SCHEMA_NAME(object_id) AS [Schema], name AS [ObjectName], type_desc
FROM sys.objects
WHERE OBJECT_DEFINITION(object_id) LIKE ''%' + @SearchString + '%''
AND type IN (''P'', ''FN'', ''IF'', ''TF'')
;'
FROM sys.databases
WHERE state = 0 -- Online databases only
AND database_id > 4 -- ไม่รวม system databases (master, model, msdb, tempdb)

-- รันคำสั่ง SQL ที่รวมกันทั้งหมด
EXEC sp_executesql @SQL
-------------------------------------------------------------------------

SELECT ROUTINE_NAME, ROUTINE_DEFINITION
FROM DB_FACTORY2.INFORMATION_SCHEMA.ROUTINES
WHERE ROUTINE_DEFINITION LIKE '%SCH%'
AND ROUTINE_TYPE='PROCEDURE'  --บอกว่าค้นหาในไหน เช่น function หรือ stored

หรือ

SELECT
o.type_desc AS ObjectType,
SCHEMA_NAME(o.schema_id) AS SchemaName,
o.name AS ObjectName
FROM sys.sql_modules m
INNER JOIN sys.objects o
ON m.object_id = o.object_id
WHERE m.definition LIKE '%W_PORCPH1%'
AND o.type IN ('P', 'V', 'FN', 'IF', 'TF')
ORDER BY
o.type_desc,
o.name;
หรือ

--Stored
SELECT *
FROM sys.procedures
WHERE OBJECT_DEFINITION(object_id) LIKE '%JATH16%'
order by name
หรือ
declare @FindText nvarchar(500) = 'sp_Export_toAccpac_Step2_FigDeliveryPlace'
SELECT
name,
CHARINDEX(@FindText, OBJECT_DEFINITION(object_id)) AS PositionFound
FROM sys.procedures
WHERE OBJECT_DEFINITION(object_id) LIKE '%'+@FindText+'%'
AND CHARINDEX(@FindText, OBJECT_DEFINITION(object_id)) > 0 -- บังคับว่าต้องเจอตำแหน่งที่มากกว่า 0
ORDER BY name;

--Function
SELECT *
FROM sys.objects
WHERE type IN ('FN', 'IF', 'TF')
and OBJECT_DEFINITION(object_id) LIKE '%JATH16%'
order by name

--Table
SELECT name
FROM sys.tables
where name like '%supplier%'

--หาชื่อ table ใน table
SELECT TABLE_NAME, COLUMN_NAME
FROM INFORMATION_SCHEMA.COLUMNS
WHERE COLUMN_NAME = 'SupplierPlantCode'
ORDER BY TABLE_NAME, COLUMN_NAME;

//trigger
SELECT
name AS TriggerName,
is_instead_of_trigger,
is_disabled,
OBJECT_DEFINITION(object_id) AS TriggerBody
FROM sys.triggers
WHERE parent_id = OBJECT_ID('tb_Master_Investment_Detail_PO');

หรือใช้ด้านล่าง
SELECT
tr.name AS TriggerName,
OBJECT_NAME(tr.parent_id) AS TableName,
tr.type_desc AS TriggerType,
OBJECT_DEFINITION(tr.object_id) AS TriggerDefinition
FROM sys.triggers tr
WHERE OBJECT_DEFINITION(tr.object_id) LIKE '%tb_Master_Investment_Detail_PO%'
```
