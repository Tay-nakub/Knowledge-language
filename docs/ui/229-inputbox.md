---
title: "กล่องรับข้อความเหตุผล (InputBox)"
category: ui
tags: ["InputBox", "reject"]
aliases: []
languages: ["csharp"]
source_rows: ["3.73"]
---

# กล่องรับข้อความเหตุผล (InputBox)

```csharp
string GetMarkup = Interaction.InputBox("Reason For Reject", "Reason : ", "", 400, 250);
if (!GetMarkup.Trim().Equals(""))
```
