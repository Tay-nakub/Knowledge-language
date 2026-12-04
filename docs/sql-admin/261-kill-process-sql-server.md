---
title: "Kill Process ที่ค้างใน SQL Server"
category: sql-admin
tags: ["kill", "opentran", "block"]
aliases: ["task manager", "end task"]
languages: ["csharp"]
source_rows: ["3.107"]
---

# Kill Process ที่ค้างใน SQL Server

ลบการทำงานค้าง ใน sql

```csharp
--DBCC opentran()
--exec sp_who2 284
--exec sp_lock 284

Kill 284 --(session_id)

284 => session_id
```
