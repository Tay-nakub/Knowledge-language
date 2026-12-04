---
title: "INSERT แล้วดึง ID ใหม่กลับมา (OUTPUT / SCOPE_IDENTITY)"
category: sql
tags: ["insert", "identity", "output"]
aliases: ["เพิ่ม", "add", "บันทึก", "save"]
languages: ["sql"]
source_rows: ["3.8"]
---

# INSERT แล้วดึง ID ใหม่กลับมา (OUTPUT / SCOPE_IDENTITY)

```sql
ออกมาด้วย   sql

คืนค่า sql
Sql คืนค่า

Update  Add
```

```sql
INSERT INTO [tb_004_VatRate]
       ([Rate] ,[Detail])
VALUES   ( 'Rate','Detail' )

select id from tb_004_VatRate where (id=SCOPE_IDENTITY())
```
