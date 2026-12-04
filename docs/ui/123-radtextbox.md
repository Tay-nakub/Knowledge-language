---
title: "ส่งค่า RadTextBox ไปอีกหน้า"
category: ui
tags: ["RadTextBox", "ส่งค่าข้ามหน้า"]
aliases: []
languages: ["csharp"]
source_rows: ["2.83"]
---

# ส่งค่า RadTextBox ไปอีกหน้า

```csharp
Telerik.WinControls.UI.RadTextBox EditorNot = new RadTextBox();
EditorNot.Text = "1";
//frm_ITServiceSearchReq a = new frm_ITServiceSearchReq(txtReqNo,StatusT,EditorNot);
frm_ITServiceSearchReq a = new frm_ITServiceSearchReq(txtReqNo, EditorNot);
a.ShowDialog();
```
