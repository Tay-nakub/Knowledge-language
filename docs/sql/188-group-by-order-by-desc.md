---
title: "GROUP BY และ ORDER BY DESC (Top N)"
category: sql
tags: ["group by", "order by", "top"]
aliases: ["จัดกลุ่ม", "กรุป", "having"]
languages: ["sql"]
source_rows: ["3.32"]
---

# GROUP BY และ ORDER BY DESC (Top N)

```sql
SELECT top 5 MakerName, total = COUNT(MakerName)
FROM DB_Main.dbo.[tb_Temp_Graph_StatusDelay]
WHERE [Month] = '10'
and [Delay] is not null
GROUP BY MakerName
ORDER BY total DESC
```
