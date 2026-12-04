---
title: "ตรวจ SQL Server ทำงานช้า: ใครรันอยู่ / Query ไหนช้า"
category: sql-admin
tags: ["performance", "slow", "ช้า"]
aliases: ["stored procedure", "stored", "store", "sp", "สโต", "สโตร์", "select", "ดึงข้อมูล", "คิวรี", "ความเร็ว"]
languages: ["sql"]
source_rows: ["3.105", "3.106", "3.108", "3.131"]
---

# ตรวจ SQL Server ทำงานช้า: ใครรันอยู่ / Query ไหนช้า

> รวมจาก 4 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## เช็ค server ว่าช้าที่ใคร

SELECT
req.session_id,
(select P.hostname from master.dbo.sysprocesses P
where P.spid > 50
and      P.status not in ('background', 'sleeping')
and      P.cmd not in ('AWAITING COMMAND'
,'MIRROR HANDLER'
,'LAZY WRITER'
,'CHECKPOINT SLEEP'
,'RA MANAGER')
and loginame <> ''
and spid = req.session_id) as [User]

,(select right(convert(varchar,
dateadd(ms, datediff(ms, P.last_batch, getdate()), '1900-01-01'),
121), 12)  from master.dbo.sysprocesses P
where P.spid > 50
and      P.status not in ('background', 'sleeping')
and      P.cmd not in ('AWAITING COMMAND'
,'MIRROR HANDLER'
,'LAZY WRITER'
,'CHECKPOINT SLEEP'
,'RA MANAGER')
and loginame <> ''
and spid = req.session_id) as [batch_duration]

,(select P.program_name from master.dbo.sysprocesses P
where P.spid > 50
and      P.status not in ('background', 'sleeping')
and      P.cmd not in ('AWAITING COMMAND'
,'MIRROR HANDLER'
,'LAZY WRITER'
,'CHECKPOINT SLEEP'
,'RA MANAGER')
and loginame <> ''
and spid = req.session_id) as [Program_Name]

,req.status,
req.command,
req.cpu_time,
req.total_elapsed_time/1000 as Total_Elapse_Second
,start_time
,sqltext.TEXT
FROM sys.dm_exec_requests req
CROSS APPLY sys.dm_exec_sql_text(sql_handle) AS sqltext
Order by req.total_elapsed_time desc

## ดูว่า sql ใครทำงานอยู่

เช็ค ความช้า sql

SELECT TOP 10 SUBSTRING(qt.TEXT, (qs.statement_start_offset/2)+1,
((CASE qs.statement_end_offset
WHEN -1 THEN DATALENGTH(qt.TEXT)
ELSE qs.statement_end_offset
END - qs.statement_start_offset)/2)+1),
qs.execution_count,
qs.total_logical_reads, qs.last_logical_reads,
qs.total_logical_writes, qs.last_logical_writes,
qs.total_worker_time,
qs.last_worker_time,
qs.total_elapsed_time/1000000 total_elapsed_time_in_S,
qs.last_elapsed_time/1000000 last_elapsed_time_in_S,
qs.last_execution_time,
qp.query_plan
FROM sys.dm_exec_query_stats qs
CROSS APPLY sys.dm_exec_sql_text(qs.sql_handle) qt
CROSS APPLY sys.dm_exec_query_plan(qs.plan_handle) qp
ORDER BY qs.total_logical_reads DESC -- logical reads
-- ORDER BY qs.total_logical_writes DESC -- logical writes
-- ORDER BY qs.total_worker_time DESC -- CPU time

## เช็คการทำงานช้า sql server

```sql
USE DB_Main

SELECT
req.session_id,
(select P.hostname from master.dbo.sysprocesses P
where P.spid > 50
and      P.status not in ('background', 'sleeping')
and      P.cmd not in ('AWAITING COMMAND'
,'MIRROR HANDLER'
,'LAZY WRITER'
,'CHECKPOINT SLEEP'
,'RA MANAGER')
and loginame <> ''
and spid = req.session_id) as [User]

,(select right(convert(varchar,
dateadd(ms, datediff(ms, P.last_batch, getdate()), '1900-01-01'),
121), 12)  from master.dbo.sysprocesses P
where P.spid > 50
and      P.status not in ('background', 'sleeping')
and      P.cmd not in ('AWAITING COMMAND'
,'MIRROR HANDLER'
,'LAZY WRITER'
,'CHECKPOINT SLEEP'
,'RA MANAGER')
and loginame <> ''
and spid = req.session_id) as [batch_duration]

,(select P.program_name from master.dbo.sysprocesses P
where P.spid > 50
and      P.status not in ('background', 'sleeping')
and      P.cmd not in ('AWAITING COMMAND'
,'MIRROR HANDLER'
,'LAZY WRITER'
,'CHECKPOINT SLEEP'
,'RA MANAGER')
and loginame <> ''
and spid = req.session_id) as [Program_Name]

,req.status,
req.command,
req.cpu_time,
req.total_elapsed_time/1000 as Total_Elapse_Second
,start_time
,sqltext.TEXT
FROM sys.dm_exec_requests req
CROSS APPLY sys.dm_exec_sql_text(sql_handle) AS sqltext
Order by req.total_elapsed_time desc
```

## Sql server query สำหรับเช็คว่าสโตหรือ table ไหน ช้า

เช็คความเร็ว

```sql
SELECT
i.name,
s.user_seeks,
s.user_scans,
s.user_updates
FROM sys.indexes i
LEFT JOIN sys.dm_db_index_usage_stats s
ON i.object_id = s.object_id
AND i.index_id = s.index_id
WHERE OBJECT_NAME(i.object_id) = 'tb_JobReqMaterial'
ORDER BY s.user_updates DESC;

SELECT TOP 20
DB_NAME(st.dbid) AS DatabaseName,
qs.execution_count,
qs.total_elapsed_time / qs.execution_count AS avg_elapsed_time_ms,
qs.total_worker_time / qs.execution_count AS avg_cpu_time_ms,
qs.total_logical_reads / qs.execution_count AS avg_reads,
st.text
FROM sys.dm_exec_query_stats qs
CROSS APPLY sys.dm_exec_sql_text(qs.sql_handle) st
WHERE DB_NAME(st.dbid) = 'DB_FACTORY2'
ORDER BY qs.total_elapsed_time / qs.execution_count DESC;

SELECT TOP 20
DB_NAME(st.dbid) AS DatabaseName,
qs.execution_count,
CAST(qs.total_elapsed_time / qs.execution_count / 1000.0 AS DECIMAL(18,2)) AS AvgElapsedMs,
CAST(qs.total_worker_time / qs.execution_count / 1000.0 AS DECIMAL(18,2)) AS AvgCpuMs,
CAST(qs.total_logical_reads / qs.execution_count AS DECIMAL(18,2)) AS AvgReads,
SUBSTRING(st.text,
    (qs.statement_start_offset/2)+1,
    (
        (CASE qs.statement_end_offset
            WHEN -1 THEN DATALENGTH(st.text)
            ELSE qs.statement_end_offset
        END - qs.statement_start_offset)/2
    ) + 1
) AS QueryText
FROM sys.dm_exec_query_stats qs
CROSS APPLY sys.dm_exec_sql_text(qs.sql_handle) st
WHERE DB_NAME(st.dbid) = 'DB_FACTORY2'
ORDER BY AvgElapsedMs DESC;

SELECT
migs.avg_total_user_cost,
migs.avg_user_impact,
mid.statement,
mid.equality_columns,
mid.inequality_columns,
mid.included_columns
FROM sys.dm_db_missing_index_groups mig
INNER JOIN sys.dm_db_missing_index_group_stats migs
ON mig.index_group_handle = migs.group_handle
INNER JOIN sys.dm_db_missing_index_details mid
ON mig.index_handle = mid.index_handle
ORDER BY migs.avg_user_impact DESC;
```
