---
title: "เปิด Form ที่เปิดอยู่แล้วให้ Show ของเดิม"
category: ui
tags: ["OpenForms", "Show", "ShowDialog"]
aliases: ["ฟอร์ม", "หน้าโปรแกรม", "หน้าจอ", "window"]
languages: ["csharp"]
source_rows: ["3.13", "3.14"]
---

# เปิด Form ที่เปิดอยู่แล้วให้ Show ของเดิม

หน้าต่างใหม่

Show.
ShowDialog

```csharp
foreach (Form CreatePO in Application.OpenForms)
{
    if (CreatePO.GetType() == typeof(CreatePO))
    {
        CreatePO.Activate();
        return;
    }
}

CreatePO newForm = new CreatePO();
//newForm.MdiParent = this;
newForm.Show();
```

![เปิด Form ที่เปิดอยู่แล้วให้ Show ของเดิม](../../images/171-form-show-1.png)
