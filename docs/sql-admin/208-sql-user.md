---
title: "ดูว่า SQL ใช้ User และเครื่องอะไร"
category: sql-admin
tags: ["user", "host_name", "system_user"]
aliases: []
languages: ["sql"]
source_rows: ["3.52"]
---

# ดูว่า SQL ใช้ User และเครื่องอะไร

Get user ชื่อเครื่องคอมพิวเตอร์ ผ่าน sql

```sql
DECLARE @sys_usr char(30)

SET @sys_usr = SYSTEM_USER

SELECT 'The current system user is: '+ @sys_usr

GO

---User เครื่องคอม
SELECT HOST_NAME() AS HostName, SUSER_NAME() LoggedInUser
```
