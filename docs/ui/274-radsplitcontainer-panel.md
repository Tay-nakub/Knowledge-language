---
title: "RadSplitContainer: ปรับขนาดและซ่อน Panel"
category: ui
tags: ["RadSplitContainer", "collapse"]
aliases: []
languages: ["csharp"]
source_rows: ["3.121", "3.123"]
---

# RadSplitContainer: ปรับขนาดและซ่อน Panel

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## radSplitContainer1

ปรับขนาด size

```csharp
splitPanel1.SizeInfo.SizeMode = Telerik.WinControls.UI.Docking.SplitPanelSizeMode.Relative;
splitPanel2.SizeInfo.SizeMode = Telerik.WinControls.UI.Docking.SplitPanelSizeMode.Relative;

splitPanel1.SizeInfo.RelativeRatio = new SizeF(0.20f, 0f);//SizeF(0.33f, 0f);
splitPanel2.SizeInfo.RelativeRatio = new SizeF(0.80f, 0f);//SizeF(0.66f, 0f);

toolWindow2.AutoHide(); //ปรับให้ Auto ซ่อน
```

## radSplitContainer1

ซ่อน หรือ Visible

```csharp
this.radSplitContainer1.EnableCollapsing = true;
this.radSplitContainer1.UseSplitterButtons = true;
```

![RadSplitContainer: ปรับขนาดและซ่อน Panel](../../images/274-radsplitcontainer-panel-1.png)
