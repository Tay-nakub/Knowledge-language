---
title: "KeyDown: รับเฉพาะตัวเลข"
category: ui
tags: ["KeyDown", "KeyPress", "number only", "validation"]
aliases: []
languages: ["csharp"]
source_rows: ["0.39"]
---

# KeyDown: รับเฉพาะตัวเลข

ตัวอย่างเช็คการใส่ขอ้มูลเป็นตัวเลขเท่านั้น
ใส่เฉพราะตัวเลข

```csharp
private void txtITAsset_KeyDown(object sender, KeyEventArgs e)
{
    if (e.KeyCode == Keys.Enter)
    {
        MessageBox.Show("aaaa");
    }
}

if (!Char.IsNumber(e.KeyChar) && !Char.IsControl(e.KeyChar))
{
    //The char is not a number or a control key
    //Handle the event so the key press is accepted
    e.Handled = true;
    //Get out of there - make it safe to add stuff after the if statement
    return;
}
```
