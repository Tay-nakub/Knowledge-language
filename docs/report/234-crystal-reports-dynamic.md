---
title: "Crystal Reports กำหนดจำนวนทศนิยมแบบ Dynamic"
category: report
tags: ["crystal reports", "decimal"]
aliases: ["รายงาน", "rpt", "print", "ปริ้น", "พิมพ์"]
languages: ["csharp"]
source_rows: ["3.79"]
---

# Crystal Reports กำหนดจำนวนทศนิยมแบบ Dynamic

ไดนามิค จำนวนทศนิยมใน Report

```csharp
https://apps.support.sap.com/sap/support/knowledge/public/en/1212821

//Code

WhilePrintingRecords;
numberVar counter := 0;
numberVar numericValue := <INSERT YOUR NUMERIC FIELD HERE>;
While truncate(numericValue) < numericValue do
(
    numericValue := numericValue * 10;
    counter := counter + 1
);
counter;

//------------------
```

![Crystal Reports กำหนดจำนวนทศนิยมแบบ Dynamic](../../images/234-crystal-reports-dynamic-1.png)
