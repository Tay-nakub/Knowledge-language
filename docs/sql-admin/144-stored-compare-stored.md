---
title: "เปรียบเทียบ Stored ระหว่าง 2 ฐานข้อมูล (Compare Stored)"
category: sql-admin
tags: ["compare", "stored procedure"]
aliases: ["sp", "สโต", "สโตร์"]
languages: ["sql"]
source_rows: ["2.108", "3.68"]
---

# เปรียบเทียบ Stored ระหว่าง 2 ฐานข้อมูล (Compare Stored)

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## เช็คสโตของ 2 Table ว่าเท่ากันหรือไม่

(Compare Stored)

```sql
select t1.name,t1.modify_date,t2.modify_date
from FACTORY2.sys.procedures t1
join DB_FACTORY2.sys.procedures t2 on t1.name  = t2.name
and  object_definition(t1.object_id) <>  object_definition(t2.object_id)
```

## Sql server compare stored

```sql
--เปรียบเทียบการแก้ไข Stored
   select t1.name,t1.modify_date,t2.modify_date
   ,object_definition(t1.object_id)  as t1_a
   ,object_definition(t2.object_id)  as t2_b

from DB_Main_Phase3_Test2.sys.procedures t1
join DB_Main_Phase3.sys.procedures t2 on t1.name  = t2.name
and  object_definition(t1.object_id) <>  object_definition(t2.object_id)
order by name

-------------------------------------------
DECLARE @DB1 varchar(50)
SET @DB1 = 'DB_Main_Phase3_Import'
DECLARE @DB2 varchar(50)
SET @DB2 = 'DB_Main_Phase3'

EXEC('SELECT
    t1.name as DB1_Name,
    t2.name as DB2_Name
  FROM '
    + @DB1 +'.sys.procedures t1
  FULL OUTER JOIN '
+ @DB2 + '.sys.procedures t2
  on t1.name = t2.name
  where t1.object_id IS NULL
  OR t2.object_id IS NULL')

-----------เปรียบเทียบ Table-------------------------------------------
DECLARE @DB1 varchar(50)
SET @DB1 = 'DB_Main_Phase3_Import'
DECLARE @DB2 varchar(50)
SET @DB2 = 'DB_Main_Phase3_Test'

EXEC('SELECT
    t1.name as DB1_Name,
    t2.name as DB2_Name
  FROM '
    + @DB1 +'.sys.tables t1
  FULL OUTER JOIN '
+ @DB2 + '.sys.tables t2
  on t1.name = t2.name
  where t1.object_id IS NULL
  OR t2.object_id IS NULL')
```
