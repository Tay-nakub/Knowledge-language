---
title: "LIKE และ NOT LIKE ใน SQL"
category: sql
tags: ["LIKE", "NOT LIKE", "where", "ค้นหา"]
aliases: ["filter", "ฟิวเตอร์", "กรอง", "search", "find"]
languages: ["sql"]
source_rows: ["2.6", "2.32"]
---

# LIKE และ NOT LIKE ใน SQL

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การใช้ like sql

createDate like '%' + '2015' +'%'

## Not like

```sql
select * from [DB_ITAsset].[dbo].[tb_Equipment]
where (ITAsset not like 'IT' + '%')
```
