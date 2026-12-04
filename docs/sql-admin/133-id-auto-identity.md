---
title: "หาตารางที่มี ID แบบ Auto (Identity)"
category: sql-admin
tags: ["identity", "auto increment"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด"]
languages: ["sql"]
source_rows: ["2.93"]
---

# หาตารางที่มี ID แบบ Auto (Identity)

```sql
select COLUMN_NAME, TABLE_NAME
from INFORMATION_SCHEMA.COLUMNS
where COLUMNPROPERTY(object_id(TABLE_SCHEMA+'.'+TABLE_NAME), COLUMN_NAME, 'IsIdentity') = 1
order by TABLE_NAME
```
