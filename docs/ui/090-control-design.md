---
title: "Control หายจากหน้า Design จะเอากลับมาอย่างไร"
category: ui
tags: ["InitializeComponent", "designer"]
aliases: []
languages: ["csharp"]
source_rows: ["2.47"]
---

# Control หายจากหน้า Design จะเอากลับมาอย่างไร

```csharp
ไปที่ =>   InitializeComponent();
กด F12
ไปเลือก redpanel ที่ต้องการให้แสดง
พิมข้อความตามด้านล่าง (ชื่อControl)

this.radPanel2.Controls.Add(this.statusStrip1);
```
