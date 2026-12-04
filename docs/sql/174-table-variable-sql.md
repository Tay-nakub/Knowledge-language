---
title: "ตัวแปรตาราง (Table Variable) ใน SQL"
category: sql
tags: ["table variable", "declare table"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "datatable", "data table", "datable"]
languages: ["csharp", "sql"]
source_rows: ["3.17", "3.50"]
---

# ตัวแปรตาราง (Table Variable) ใน SQL

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Sql server

Data table
Function

Data table datable

```sql
DECLARE @rowcount1 TABLE (Value int)

delete @rowcount1
INSERT INTO @rowcount1
    exec DB_Main.dbo.G5_Graph01_Delay @Year,@Month,'Ontime'
SELECT @Ontime = COUNT(*) FROM @rowcount1
--SELECT @Ontime

declare @DT table (Dept varchar(50),C int)
```

## Sql server datatable

```csharp
DECLARE @rowcount1 TABLE (MakerName varchar(256),[Total] int,[Month] varchar(2))
delete @rowcount1
```
