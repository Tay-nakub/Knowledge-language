---
title: "ส่งตัวแปร RadTextBox ข้ามหน้า (Telerik)"
category: ui
tags: ["RadTextBox", "telerik", "ส่งค่าข้ามหน้า"]
aliases: ["teltrik", "telelik"]
languages: ["csharp"]
source_rows: ["0.18"]
---

# ส่งตัวแปร RadTextBox ข้ามหน้า (Telerik)

```csharp
Telerik.WinControls.UI.RadTextBox ITusertemp ;//ประกาศตัวรับ
public frm_EditCutOff(Telerik.WinControls.UI.RadTextBox ITuser)//การส่งตัวแปรแบบ textBox ของ Telerik ตัวรับก็ต้องเป็น Telerik
{
    InitializeComponent();
    ITusertemp = ITuser;
}
```
