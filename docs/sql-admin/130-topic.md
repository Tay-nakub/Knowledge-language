---
title: "ดูจำนวนตาราง จำนวนแถว และขนาดของแต่ละตาราง"
category: sql-admin
tags: ["sys.tables", "row count", "size"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "row", "บรรทัด", "บันทัด", "column", "คอลัมน์", "คอลัม", "culumns", "cullom"]
languages: ["sql"]
source_rows: ["2.90", "2.92"]
---

# ดูจำนวนตาราง จำนวนแถว และขนาดของแต่ละตาราง

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การหาว่าใน database มีทั้งหมด กี่ table และใน table มีกี่คอลัม และ มีกี่ Row มีขนาดเท่าไร

Sql#

Check
ขนาดของข้อมูล

```sql
USE DB_ITAsset
GO
CREATE TABLE #temp (
table_name sysname ,
row_count INT,
reserved_size VARCHAR(50),
data_size VARCHAR(50),
index_size VARCHAR(50),
unused_size VARCHAR(50))
SET NOCOUNT ON
INSERT #temp
EXEC sp_msforeachtable 'sp_spaceused ''?'''
SELECT a.table_name,
a.row_count,
COUNT(*) AS col_count,
a.data_size
FROM #temp a
INNER JOIN information_schema.columns b
ON a.table_name collate database_default
= b.table_name collate database_default
GROUP BY a.table_name, a.row_count, a.data_size
ORDER BY CAST(REPLACE(a.data_size, ' KB', '') AS integer) DESC
DROP TABLE #temp
select * from DB_ITAsset_20151020.dbo.tb_02Req_ITServiceRequisition
except
select * from DB_ITAsset.dbo.tb_02Req_ITServiceRequisition
```

## การหา Table นั่นมี กี่ Row

Find
Check
sql

SELECT t.name, s.row_count from sys.tables t
JOIN sys.dm_db_partition_stats s
ON t.object_id = s.object_id
AND t.type_desc = 'USER_TABLE'
AND t.name not like '%dss%'
AND s.index_id IN (0,1)
