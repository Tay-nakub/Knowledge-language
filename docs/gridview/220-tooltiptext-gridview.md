---
title: "ToolTipText ใน GridView"
category: gridview
tags: ["tooltip"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด"]
languages: ["csharp"]
source_rows: ["3.64"]
---

# ToolTipText ใน GridView

```csharp
private void MasterTemplate_ToolTipTextNeeded(object sender, ToolTipTextNeededEventArgs e)
{
    try
    {
        GridDataCellElement cell = sender as GridDataCellElement;
        if (cell != null)
        {
            if (cell.Data.Name == "dgvType_of_a_goods_1")
            {
                //e.ToolTipText = cell.Value.ToString();
                if (cell.Value.ToString() == "IT")
                    e.ToolTipText = "กรุณาแนบเอกสาร IT Service Requistion (F-IT-004) ที่ช่อง Attach File";
                else if (cell.Value.ToString() == "Measuring")
                    e.ToolTipText = "กรุณาแนบเอกสาร QA MEMO FORM (F-QA-041) ที่ช่อง Attach File";
                else if (cell.Value.ToString() == "M/T Section")
                    e.ToolTipText = "กรุณาแนบเอกสาร ใบงานซ่อมบำรุง (F-PD-001) หรือแนบเอกสาร IT Service Requistion (F-IT-004) ที่ช่อง Attach File";
                else
                    e.ToolTipText = cell.Value.ToString();

            }
        }
    }
    catch { }
}
```
