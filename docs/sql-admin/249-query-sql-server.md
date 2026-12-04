---
title: "ดูประวัติ Query ที่รันใน SQL Server"
category: sql-admin
tags: ["history", "dm_exec_query_stats"]
aliases: ["select", "ดึงข้อมูล", "คิวรี"]
languages: ["sql"]
source_rows: ["3.95"]
---

# ดูประวัติ Query ที่รันใน SQL Server

```sql
SELECT deqs.last_execution_time AS [Time]
,dest.TEXT AS [Query]
,deqs.*
FROM sys.dm_exec_query_stats AS deqs
CROSS APPLY sys.dm_exec_sql_text(deqs.sql_handle) AS dest
where dest.TEXT like '%2120305370%'
ORDER BY deqs.last_execution_time DESC

https://dba.stackexchange.com/questions/135078/how-to-get-history-of-queries-executed-with-username-in-sql

http://www.jochenhebbrecht.be/site/2013-03-30/database/logging-all-queries-executed-mssql-database

https://www.systoolsgroup.com/how-to/view-log-file-of-sql-server/
```
