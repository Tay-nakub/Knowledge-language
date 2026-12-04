---
title: "แสดงเลขลำดับแถวใน SELECT (ROW_NUMBER)"
category: sql
tags: ["ROW_NUMBER", "running number", "เลขบรรทัด"]
aliases: ["datetime", "date", "วันที่", "วันเดือนปี", "เวลา", "time", "timespan", "ดึงข้อมูล", "query", "คิวรี", "filter", "ฟิวเตอร์", "กรอง", "search", "ค้นหา", "find", "บรรทัด", "บันทัด", "run number", "ลำดับที่"]
languages: ["csharp"]
source_rows: ["0.28", "1.6"]
---

# แสดงเลขลำดับแถวใน SELECT (ROW_NUMBER)

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## ใน sql ถ้าเวลา ค้นหาหรือ select อยากให้โชว์เลขบรรทัดด้วย จะใช้วิธีนี้ก็ได้ [No] คือค่าที่จะให้แสดงในช่องไหน

```csharp
ROW_NUMBER() OVER( ORDER BY id ) as [No]
```

## การ select sql โดยเอาค่า ลำดับมาด้วย

```csharp
ROW_NUMBER() OVER( ORDER BY id ) as [No]

ด้านล่างคือจะรีเซตใหม่ถ้ากลุ่มเปลี่ยน
,ROW_NUMBER() OVER (PARTITION BY p.ContactID ORDER BY p.ContactID) as [No]
```
