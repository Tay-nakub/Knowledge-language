---
title: "Shrink Log ลดขนาดไฟล์ Log"
category: sql-admin
tags: ["shrink", "log"]
aliases: ["file", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["sql"]
source_rows: ["3.66"]
---

# Shrink Log ลดขนาดไฟล์ Log

ลบ log
Sql server

```sql
USE [DB_Main_Costing]
GO
DBCC SHRINKDATABASE(N'DB_Main_Costing', 1, TRUNCATEONLY)
```
