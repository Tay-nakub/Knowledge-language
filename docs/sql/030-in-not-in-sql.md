---
title: "ใช้ IN และ NOT IN ใน SQL"
category: sql
tags: ["IN", "NOT IN", "where"]
aliases: []
languages: ["sql"]
source_rows: ["0.35", "2.57"]
---

# ใช้ IN และ NOT IN ใน SQL

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## SQL การใช้ หรือ (,)

```sql
where  [Type] in ('PC','NB')
```

## Not in sql server

```sql
select  *
from [DB_ITAsset].dbo.tb_Equipment
where
(ITAsset not in (select ITAsset from [DB_ITAsset].dbo.tb_Master_Software_equ where [Status] ='Active' ))
    and [Status] = 1
      and Group_Equ = 'Software'
```
