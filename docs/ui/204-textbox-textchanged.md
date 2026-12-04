---
title: "กรองข้อมูลจาก TextBox (TextChanged)"
category: ui
tags: ["filter", "TextChanged"]
aliases: ["ฟิวเตอร์", "search", "ค้นหา", "find"]
languages: ["csharp"]
source_rows: ["3.48"]
---

# กรองข้อมูลจาก TextBox (TextChanged)

```csharp
private void txtStatus1_TextChanged(object sender, EventArgs e)
{
    BindingSource bs = new BindingSource();
    bs.DataSource = dataGridView1.DataSource;
    bs.Filter = dataGridView1.Columns[1].HeaderText.ToString() + " LIKE '%" + txtStatus1.Text + "%'";
    dataGridView1.DataSource = bs;
}
```
