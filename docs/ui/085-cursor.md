---
title: "เปลี่ยน Cursor เป็นรอโหลดขณะทำงาน"
category: ui
tags: ["Cursor", "WaitCursor"]
aliases: ["loop", "วนลูป", "foreach", "while", "fetch"]
languages: ["csharp"]
source_rows: ["2.42"]
---

# เปลี่ยน Cursor เป็นรอโหลดขณะทำงาน

```csharp
try
{
        this.Cursor = Cursors.WaitCursor;

        var G = GetData.SP_1044_EQU_SelectLose().ToList();

            gvEditCutOff.DataSource = G;

}
catch { }
finally { this.Cursor = Cursors.Default; }
```
