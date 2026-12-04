---
title: "ส่งอีเมลผ่าน SQL Server (Database Mail)"
category: sql-admin
tags: ["database mail", "sp_send_dbmail", "email"]
aliases: ["stored procedure", "stored", "store", "sp", "สโต", "สโตร์"]
languages: ["sql"]
source_rows: ["3.125"]
---

# ส่งอีเมลผ่าน SQL Server (Database Mail)

Sent mail

```sql
https://www.c-sharpcorner.com/article/configure-database-mail-send-email-from-sql-server-database/

https://www.c-sharpcorner.com/article/configure-database-mail-send-email-from-sql-server-database/

https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-send-dbmail-transact-sql?view=sql-server-ver16

use msdb
go
EXEC msdb.dbo.sp_send_dbmail
@profile_name = 'TestMailProfile',
@recipients = 'user@example.com',
@copy_recipients = 'user@example.com;user@example.com',
@subject = 'DataBase Mail Test',
@body = 'This is a test e-mail.';

DECLARE @tableHTML NVARCHAR(MAX);
SET @tableHTML = N'<H1>Test send mail by sql</H1>' + N'<table border="1">'
+ N'<tr><th>GroupProduct</th><th>PDTLine</th>'
+ N'<th>Type</th><th>UnlockBy</th><th>ErrorBy</th>'
+ N'<th>ErrorDate</th></tr>'
+ CAST((
        SELECT top 20 td = a.GroupProduct, '',
            td = a.PDTLine, '',
            td = a.Type, '',
            td = a.UnlockBy, '',
            td = a.ErrorBy, '',
            td = a.ErrorDate
        FROM [DB_Main_WMS].[dbo].[tbt_Abnormal] a

        FOR XML PATH('tr'),
            TYPE
        ) AS NVARCHAR(MAX))
+ N'</table>';

EXEC msdb.dbo.sp_send_dbmail
@profile_name = 'TestMailProfile',
@recipients = 'user@example.com',
@subject = 'Test send mail system',
@body = @tableHTML,
@body_format = 'HTML';
```
