---
title: "ProgressBar แสดงความคืบหน้า"
category: ui
tags: ["ProgressBar"]
aliases: []
languages: ["csharp"]
source_rows: ["2.46"]
---

# ProgressBar แสดงความคืบหน้า

```csharp
progressBar1.Visible = true;
progressBar1.Maximum = 100;
progressBar1.Minimum = 0;

int icount=0;
foreach (var r in g)
{

      progressBar1.Value = icount + 1;
  icount = icount + 1;
      progressBar1.PerformStep();
  }
```
