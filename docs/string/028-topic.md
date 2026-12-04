---
title: "เติมเลข 0 ข้างหน้าให้ครบ 3 หลัก (001)"
category: string
tags: ["RIGHT", "padding", "sql"]
aliases: []
languages: ["csharp"]
source_rows: ["0.33"]
---

# เติมเลข 0 ข้างหน้าให้ครบ 3 หลัก (001)
การเอาค่า3หลัก หากมีแค่หนึ่งหลักแต่อยากได้3 เช่น มี 1 ต้องการ 001 ใช้ right  

sql
DEclare @A int set @A=1
select 'IT'+Convert(varchar(10),year(getdate()))+right('00'+Convert(varchar(10),Month(getdate())),2)+'-'+right('000'+Convert(varchar(10),@A),3)
```
