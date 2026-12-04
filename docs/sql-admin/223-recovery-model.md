---
title: "ดู Recovery Model ของฐานข้อมูล"
category: sql-admin
tags: ["recovery model"]
aliases: []
languages: ["sql"]
source_rows: ["3.67"]
---

# ดู Recovery Model ของฐานข้อมูล

```sql
SELECT name, recovery_model_desc
FROM sys.databases
   WHERE name = 'model' ;

--SIMPLE
--FULL

USE DB_Main_Phase3_Test
ALTER DATABASE DB_Main_Phase3_Test SET RECOVERY SIMPLE ;
```
