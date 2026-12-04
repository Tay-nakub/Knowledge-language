---
title: "RadPageView: เลือกหน้า ลำดับหน้า และซ่อนหน้า"
category: ui
tags: ["RadPageView", "SelectedPage", "visible"]
aliases: []
languages: ["csharp"]
source_rows: ["0.32", "0.37", "2.95"]
---

# RadPageView: เลือกหน้า ลำดับหน้า และซ่อนหน้า

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การกำหนดPageview ว่าให้ขึ้น page ไหน

```csharp
radPageView1.SelectedPage = radPageViewPage3;
```

## การขยับ หัว PageView ให้ลำดับการขึ้นว่า ต้องการให้ Page ไหนแสดงก่อน

อยู่ที Properties
-Page
       - (Collection)

## radpageView

ซ่อน
visble

```csharp
//ซ่อน Pageview
radPageView2.Pages[5].Item.Visibility = ElementVisibility.Collapsed;
radPageView2.Pages[6].Item.Visibility = ElementVisibility.Collapsed;
```
