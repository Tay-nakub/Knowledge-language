---
title: "ย้ายข้อมูลจากตารางหนึ่งไปอีกตาราง (INSERT INTO ... SELECT)"
category: sql
tags: ["insert", "select"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "เพิ่ม", "add", "บันทึก", "save", "ดึงข้อมูล", "query", "คิวรี"]
languages: ["sql"]
source_rows: ["0.5"]
---

# ย้ายข้อมูลจากตารางหนึ่งไปอีกตาราง (INSERT INTO ... SELECT)

```sql
INSERT INTO [DB_ITAsset].[dbo].[tb_ComSoftware]
         ([ITAsset]
         ,[Software]
         ,[Date]
         ,[ID])
  SELECT [ITAsset]
    ,[Software]
    ,[Date]
    ,[ID]
FROM [IT_ASSET].[dbo].[tb_ComSoftware]
```
