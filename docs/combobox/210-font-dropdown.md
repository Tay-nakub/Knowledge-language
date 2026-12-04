---
title: "เพิ่ม Font ลง DropDown"
category: combobox
tags: ["font", "dropdown"]
aliases: ["combobox", "compobox", "combo", "ddl", "dropdownlist", "raddropdown", "ดรอปดาวน์", "insert", "add", "บันทึก", "save"]
languages: ["csharp"]
source_rows: ["3.54"]
---

# เพิ่ม Font ลง DropDown

Dropdown telerik
เพิ่ม get

```csharp
// ADD Font ลง dropdown ddlFontHD
foreach (FontFamily fam in FontFamily.Families)
{
    ddlFontHD.Items.Add(fam.Name);
}
```
