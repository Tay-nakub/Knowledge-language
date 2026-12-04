---
title: "สุ่มตัวเลข Random (SQL และ C#)"
category: string
tags: ["random", "rand"]
aliases: []
languages: ["csharp"]
source_rows: ["2.121", "2.122"]
---

# สุ่มตัวเลข Random (SQL และ C#)

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Function Random Sql server

Rand

```csharp
select
ABS(CAST(CAST(NEWID() AS VARBINARY) AS INT)) AS [RandomNumber]
,CONVERT(varchar(255), NEWID()) as rr
```

## ฟังก์ชัน Random เลข   สุ่ม

```csharp
Random Rd = new Random();
string Rand = (Rd.Next(0, 9999) * 1000.00).ToString();
```
