---
title: "RadDropDownList ปิดการเลื่อนด้วยลูกกลิ้งเมาส์"
category: combobox
tags: ["RadDropDownList", "mouse wheel"]
aliases: []
languages: ["csharp"]
source_rows: ["3.124"]
---

# RadDropDownList ปิดการเลื่อนด้วยลูกกลิ้งเมาส์

การทำให้ DropDown ไม่สามารถใช้งาน scroll mouse ได้

```csharp
radDropDown
ddlTypeCheckOther.EnableMouseWheel = false;
ไม่ให้ใช้ Mouse Scroll

void radDropDownList1_PopupOpened(object sender, EventArgs e)
{
radDropDownList1.EnableMouseWheel = true;
}

void radDropDownList1_PopupClosed(object sender, Telerik.WinControls.UI.RadPopupClosedEventArgs args)
{
radDropDownList1.EnableMouseWheel = false;
}

----------------------------------------------------------

ไม่ให้ใช้ Mouse Scroll ใน  RadMultiColumnComboBox
 cboDepartment.ScrollOnMouseWheel = false;
private void cboDepartment_DropDownOpened(object sender, EventArgs e)
       {
           //cboDepartment.ScrollOnMouseWheel = true;
       }

       private void cboDepartment_DropDownClosed(object sender, RadPopupClosedEventArgs args)
       {
           //cboDepartment.ScrollOnMouseWheel = false;
       }
```
