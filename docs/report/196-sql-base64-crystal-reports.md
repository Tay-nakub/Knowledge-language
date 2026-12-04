---
title: "SQL แปลง Base64 เป็นรูปสำหรับ Crystal Reports"
category: report
tags: ["base64", "image", "crystal reports"]
aliases: ["รายงาน", "rpt", "print", "ปริ้น", "พิมพ์"]
languages: ["csharp"]
source_rows: ["3.40"]
---

# SQL แปลง Base64 เป็นรูปสำหรับ Crystal Reports

```csharp
,CAST(REPLACE(b.[SignApprove3],'data:image/jpeg;base64,','') AS xml).value('xs:base64Binary(.)', 'varbinary(max)') AS Sign_Approve3

ตัวออย่างจาก project DB_Main_RiskAssessment
```
