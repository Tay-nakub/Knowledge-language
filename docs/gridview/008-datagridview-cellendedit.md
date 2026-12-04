---
title: "DataGridView แก้ไขข้อมูลแล้วเข้า CellEndEdit"
category: gridview
tags: ["CellEndEdit", "event"]
aliases: ["grid view", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "update", "อัพเดต"]
languages: ["csharp"]
source_rows: ["0.10"]
---

# DataGridView แก้ไขข้อมูลแล้วเข้า CellEndEdit

```csharp
private void dgvHistory_CellEndEdit(object sender, DataGridViewCellEventArgs e)//การต่อ ITservice กับ ITNumber   เมื่อมีการเปลี่ยนแปลง cell จะเข้าที่ cellEndEdit

{
    string tempITservice = "";
    tempITservice =  Convert.ToString(dgvHistory.Rows[e.RowIndex].Cells["DgvITNumber"].Value);
    dgvHistory.Rows[e.RowIndex].Cells["dgvITServerReqNo"].Value = "IT" + DateTime.Today.ToString("yyyy/MM") + "-" + tempITservice;
    txtIDHis.Text = Convert.ToString(dgvHistory.Rows[e.RowIndex].Cells["DgvID"].Value );
}
```
