---
title: "แปลงเวลา (Time / TimeSpan) ใน SQL และ C#"
category: datetime
tags: ["TimeSpan", "convert", "time"]
aliases: ["datetime", "date", "วันที่", "วันเดือนปี"]
languages: ["csharp", "sql"]
source_rows: ["2.67", "3.84", "3.85"]
---

# แปลงเวลา (Time / TimeSpan) ใน SQL และ C#

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## ถ้าเป็นเวลา จะเอามาเก็บใส่ตัวแปลเวลา ใช้ TimeSpan

```csharp
TimeSpan Ts = TimeSpan.Parse(dgvBorrow.CurrentRow.Cells["ActurStartTime"].Value.ToString().Substring(0, 5));
```

## Sql convert time or datetime

```sql
select top 100 *
,replace(convert(varchar, action_time,101),'/','')
, replace(convert(varchar, action_time,108),':','')
from TTWatcher.dbo.tb_Event
where isnull(EventLogEntryIndex,0) = 0
```

## C# convert time

```csharp
//TimeSpan ts1 = new TimeSpan(14, 3, 17);
Console.WriteLine(DateTime.Now.ToString("hhmmss"));
```
