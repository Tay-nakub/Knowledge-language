---
title: "SUM / COUNT / DISTINCT ใน SQL"
category: sql
tags: ["count", "distinct", "sum"]
aliases: ["duplicate", "ซ้ำ", "ผลรวม", "summary", "รวม"]
languages: ["sql"]
source_rows: ["3.30"]
---

# SUM / COUNT / DISTINCT ใน SQL

```sql
SELECT DISTINCT COUNT(*) AS Count, STHD AS [Type]
FROM tb_PurchaseReq_Herder
GROUP BY STHD
```
