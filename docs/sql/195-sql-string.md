---
title: "SQL แปลง String เป็นรูปภาพ"
category: sql
tags: ["varbinary", "image", "convert"]
aliases: []
languages: ["csharp"]
source_rows: ["3.39"]
---

# SQL แปลง String เป็นรูปภาพ

```csharp
--SELECT CONVERT(NVARCHAR(MAX), CONVERT(VARBINARY(MAX), CONVERT(IMAGE, CAST('TEST TEXT' AS VARBINARY(MAX))),2)) -- ภาษาญุ่น
--SELECT CONVERT(IMAGE, CAST('TEST TEXT' AS VARBINARY(MAX)))
--SELECT CONVERT(IMAGE, CAST('REQ201702-0007' AS VARBINARY(MAX)))
```
