---
title: "ดูคอลัมน์ ชนิดข้อมูล และ Primary Key ของตาราง"
category: sql-admin
tags: ["columns", "data type", "primary key"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "column", "culumns", "cullom"]
languages: ["sql"]
source_rows: ["2.91"]
---

# ดูคอลัมน์ ชนิดข้อมูล และ Primary Key ของตาราง

และเก็บเป็น Type อะไร

และสามารถบอกได้ว่าตัวใดเป็น Primary key

```sql
USE [DB_Sample]

    select
s.[name]            'Schema',
t.[name]            'Table',
c.[name]            'Column',
d.[name]            'Data Type',
d.[max_length]      'Max Length',
d.[precision]       'Precision',
c.[is_identity]     'Is Id',
c.[is_nullable]     'Is Nullable',
c.[is_computed]     'Is Computed',
d.[is_user_defined] 'Is UserDefined',
t.[modify_date]     'Date Modified',
t.[create_date]     'Date created'
from        sys.schemas s
inner join  sys.tables  t
on s.schema_id = t.schema_id
inner join  sys.columns c
on t.object_id = c.object_id
inner join  sys.types   d
on c.user_type_id = d.user_type_id
where t.name like '%tb_Part%'

declare @TableName  varchar(255) set @TableName = 'tb_useraaaaa'

SELECT     c.COLUMN_NAME AS 'ColumnName'
--,c.TABLE_NAME AS  'TableName'
,c.DATA_TYPE  AS  'ColumnType'
,isnull(c.CHARACTER_MAXIMUM_LENGTH,0) AS  'ColumnType_2'

,case when c.DATA_TYPE = 'decimal' then  c.DATA_TYPE+'('+ CONVERT(varchar(10), isnulL(c.NUMERIC_PRECISION,0))+','+ CONVERT(varchar(10), isnulL(c.NUMERIC_SCALE,0))+')'
      when c.DATA_TYPE = 'nvarchar' or c.DATA_TYPE = 'varchar' then c.DATA_TYPE+'(' + CONVERT(varchar(10), isnull(c.CHARACTER_MAXIMUM_LENGTH,0)) +')'
      else c.DATA_TYPE
      end as ColumnType_3

,c.IS_NULLABLE   -- เป็น null ได้ไหม
,c.ORDINAL_POSITION   -- ลำดับการสร้าง
,isnulL(c.NUMERIC_PRECISION,0) as NUMERIC_PRECISION  -- Decimal(NUMERIC_PRECISION,.....)  หน่วย
,isnulL(c.NUMERIC_SCALE,0) NUMERIC_SCALE  -- Decimal(...,NUMERIC_SCALE)  หน่วยทศนิยม
,case when ( isnull(( SELECT top 1 u.COLUMN_NAME
    FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE u
    WHERE OBJECTPROPERTY(OBJECT_ID(CONSTRAINT_SCHEMA + '.' + QUOTENAME(CONSTRAINT_NAME)), 'IsPrimaryKey') = 1
    AND u.TABLE_NAME = c.TABLE_NAME --AND TABLE_SCHEMA = 'Schema'
    and u.COLUMN_NAME = c.COLUMN_NAME
    ),'')) <> '' then 1 else 0 end as [primarykey]

,case when ( isnull(( SELECT top 1 u.COLUMN_NAME
    FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE u
    WHERE COLUMNPROPERTY(object_id(TABLE_SCHEMA+'.'+c.TABLE_NAME), c.COLUMN_NAME, 'IsIdentity') = 1
    --AND u.TABLE_NAME = c.TABLE_NAME --AND TABLE_SCHEMA = 'Schema'
    --and u.COLUMN_NAME = c.COLUMN_NAME
    ),'')) <> '' then 1 else 0 end as IsIdentity

FROM        INFORMATION_SCHEMA.COLUMNS c
WHERE       c.TABLE_NAME = @TableName
ORDER BY    ORDINAL_POSITION

หา KEY

SELECT *
FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
WHERE OBJECTPROPERTY(OBJECT_ID(CONSTRAINT_SCHEMA + '.' + QUOTENAME(CONSTRAINT_NAME)), 'IsPrimaryKey') = 1
AND TABLE_NAME = 'tb_Temp_Table' --AND TABLE_SCHEMA = 'Schema'
```
