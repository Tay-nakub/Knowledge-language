---
title: "รวมหลายแถวเป็นข้อความเดียว (COALESCE)"
category: sql
tags: ["concatenate", "coalesce", "string_agg"]
aliases: ["row", "บรรทัด", "บันทัด", "sum", "ผลรวม", "summary"]
languages: ["sql"]
source_rows: ["3.118"]
---

# รวมหลายแถวเป็นข้อความเดียว (COALESCE)

Concatenate Rows Using COALESCE

Sql server

```sql
Declare @val Varchar(MAX);
Select @val = COALESCE(@val + ', ' + per.ContactPersonEmail, per.ContactPersonEmail)
From DB_FMS_TEST.dbo.tb_ContactPerson per where per.ContactPersonCC = 1 and per.ContactID = '0000'
Select @val as cc;

Select SUBSTRING(
(
SELECT ',' + ContactPersonEmail AS 'data()'
    FROM DB_FMS_TEST.dbo.tb_ContactPerson per where per.ContactPersonCC = 1 and per.ContactID = '0000'   FOR XML PATH('') ), 2 , 9999) As CC
```
