---
title: "Convert ไม่ได้ให้เป็น null (ISDATE)"
category: datetime
tags: ["isdate", "convert", "null"]
aliases: ["ค่าว่าง", "empty", "isnull"]
languages: ["sql"]
source_rows: ["3.22"]
---

# Convert ไม่ได้ให้เป็น null (ISDATE)

```sql
select (case when isdate('9-06-16') = 1
     then cast(cast('9-06-16' as datetime) as datetime)
end)
```
