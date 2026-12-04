---
title: "TRY / CATCH ใน SQL Server"
category: sql
tags: ["try", "catch", "transaction"]
aliases: []
languages: ["sql"]
source_rows: ["3.6"]
---

# TRY / CATCH ใน SQL Server

Sql try

```sql
BEGIN TRY
    -- Generate divide-by-zero error.
    SELECT 1/0;
END TRY
BEGIN CATCH

END CATCH;
```
