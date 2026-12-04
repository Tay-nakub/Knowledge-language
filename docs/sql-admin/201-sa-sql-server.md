---
title: "รีเซ็ตรหัสผ่าน sa ใน SQL Server"
category: sql-admin
tags: ["sa", "login", "password"]
aliases: ["ล็อกอิน"]
languages: ["sql"]
source_rows: ["3.45"]
---

# รีเซ็ตรหัสผ่าน sa ใน SQL Server

```sql
USE master
GO

ALTER LOGIN [sa] WITH PASSWORD=N'***', CHECK_POLICY = OFF
GO
```
