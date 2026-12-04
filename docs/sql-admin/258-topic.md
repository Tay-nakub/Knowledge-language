---
title: "หาตารางที่มีชื่อคอลัมน์เหมือนกัน"
category: sql-admin
tags: ["column", "find"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "filter", "ฟิวเตอร์", "กรอง", "search", "ค้นหา", "culumns", "cullom"]
languages: ["sql"]
source_rows: ["3.104"]
---

# หาตารางที่มีชื่อคอลัมน์เหมือนกัน

```sql
SELECT COLUMN_NAME,TABLE_NAME as TableName
,*
FROM INFORMATION_SCHEMA.COLUMNS
WHERE COLUMN_NAME like '%Dept%'
--and TABLE_NAME ='CUSTOMER'
--  AND TABLE_SCHEMA='HRM'
order by TABLE_NAME
```
