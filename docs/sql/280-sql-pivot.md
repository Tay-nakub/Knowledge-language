---
title: "SQL PIVOT แปลงแถวเป็นคอลัมน์"
category: sql
tags: ["pivot"]
aliases: ["row", "บรรทัด", "บันทัด", "column", "culumns", "cullom"]
languages: ["sql"]
source_rows: ["3.127"]
---

# SQL PIVOT แปลงแถวเป็นคอลัมน์

Sql server

```sql
https://blog.enterprisedna.co/sql-pivot/

SELECT StudentID, [Math], [English] FROM ( SELECT StudentID, Subject, Score FROM Scores ) AS SourceTable PIVOT ( SUM(Score) FOR Subject IN ([Math], [English]) ) AS PivotTable;
```

![SQL PIVOT แปลงแถวเป็นคอลัมน์](../../images/280-sql-pivot-1.png)

![SQL PIVOT แปลงแถวเป็นคอลัมน์](../../images/280-sql-pivot-2.png)

![SQL PIVOT แปลงแถวเป็นคอลัมน์](../../images/280-sql-pivot-3.png)
