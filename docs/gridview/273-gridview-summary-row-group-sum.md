---
title: "ผลรวมใน GridView (Summary Row / Group Sum)"
category: gridview
tags: ["sum", "SummaryRow", "group"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "แถว", "บรรทัด", "บันทัด", "group by", "จัดกลุ่ม", "กรุป", "having", "button", "ปุ่ม", "radbutton", "telerik", "teltrik", "telelik", "rad"]
languages: ["csharp"]
source_rows: ["3.11", "3.120"]
---

# ผลรวมใน GridView (Summary Row / Group Sum)

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Sum summary button

```csharp
http://docs.telerik.com/devtools/winforms/gridview/rows/summary-rows
try
{
    GridViewSummaryItem summaryItem = new GridViewSummaryItem();
    summaryItem.Name = "dgvSaveCost";
    summaryItem.AggregateExpression = "((Sum(dgvSaveCostAmt) / sum(dgvA_AmtPrice)) * 100)";
    GridViewSummaryRowItem summaryRowItem = new GridViewSummaryRowItem();
    summaryRowItem.Add(summaryItem);
    this.dgvData.SummaryRowsBottom.Add(summaryRowItem);
}
catch { }
---ตัวอย่างแบบให้ขึ้นบรรทัดเดียวกัน---------------------------------.
private void SummaryRowBottom()
{
    try
    {
        GridViewSummaryItem summaryItem = new GridViewSummaryItem("dgvSaveCost", "{0:N2}", "((Sum(dgvSaveCostAmt) / sum(dgvA_AmtPrice)) * 100)");
        //summaryItem.Name = "dgvSaveCost";
        //summaryItem.AggregateExpression = "((Sum(dgvSaveCostAmt) / sum(dgvA_AmtPrice)) * 100)";
        GridViewSummaryItem summaryItem2 = new GridViewSummaryItem();
        GridViewSummaryItem summaryItem3 = new GridViewSummaryItem();
        GridViewSummaryItem summaryItem4 = new GridViewSummaryItem();
        GridViewSummaryItem summaryItem5 = new GridViewSummaryItem();
        GridViewSummaryItem summaryItem6 = new GridViewSummaryItem();
        GridViewSummaryItem summaryItem7 = new GridViewSummaryItem();
        GridViewSummaryItem summaryItem8 = new GridViewSummaryItem();
        summaryItem2 = new GridViewSummaryItem("dgvB_UnitPrice", "{0:N2}", GridAggregateFunction.Sum);
        summaryItem3 = new GridViewSummaryItem("dgvB_AmtPrice", "{0:N2}", GridAggregateFunction.Sum);
        summaryItem4 = new GridViewSummaryItem("dgvA_UnitPrice", "{0:N2}", GridAggregateFunction.Sum);
        summaryItem5 = new GridViewSummaryItem("dgvA_AmtPrice", "{0:N2}", GridAggregateFunction.Sum);
        summaryItem6 = new GridViewSummaryItem("dgvDiffPrice_perunit", "{0:N2}", GridAggregateFunction.Sum);
        summaryItem7 = new GridViewSummaryItem("dgvOrderQty", "{0:N2}", GridAggregateFunction.Sum);
        summaryItem8 = new GridViewSummaryItem("dgvSaveCostAmt", "{0:N2}", GridAggregateFunction.Sum);
        //summaryItem3 = new GridViewSummaryItem("dgvSaveCost", "{0:N2}", GridAggregateFunction.Sum);
        GridViewSummaryRowItem summaryRowItem = new GridViewSummaryRowItem();
        summaryRowItem.Add(summaryItem);
        summaryRowItem.Add(summaryItem2);
        summaryRowItem.Add(summaryItem3);
        summaryRowItem.Add(summaryItem4);
        summaryRowItem.Add(summaryItem5);
        summaryRowItem.Add(summaryItem6);
        summaryRowItem.Add(summaryItem7);
        summaryRowItem.Add(summaryItem8);
        this.dgvData.SummaryRowsBottom.Add(summaryRowItem);
    }
    catch { }
    //try
    //{
    //    this.dgvData.MasterTemplate.ShowTotals = true;
    //    GridViewSummaryItem summaryItem = new GridViewSummaryItem("dgvB_UnitPrice", "{0:N2}", GridAggregateFunction.Sum);
    //    GridViewSummaryRowItem summaryRowItem = new GridViewSummaryRowItem();
    //    summaryRowItem.Add(summaryItem);
    //    this.dgvData.SummaryRowsBottom.Add(summaryRowItem);
    //}
    //catch { }
    //try
    //{
    //    this.dgvData.MasterTemplate.ShowTotals = true;
    //    GridViewSummaryItem summaryItem = new GridViewSummaryItem("dgvB_AmtPrice", "{0:N2}", GridAggregateFunction.Sum);
    //    GridViewSummaryRowItem summaryRowItem = new GridViewSummaryRowItem();
    //    summaryRowItem.Add(summaryItem);
    //    this.dgvData.SummaryRowsBottom.Add(summaryRowItem);
    //}
    //catch { }
    //try
    //{
    //    GridViewSummaryItem summaryItem = new GridViewSummaryItem();
    //    summaryItem.Name = "dgvA_UnitPrice";
    //    summaryItem.Aggregate = GridAggregateFunction.Sum;
    //    GridViewSummaryRowItem summaryRowItem = new GridViewSummaryRowItem();
    //    summaryRowItem.Add(summaryItem);
    //    this.dgvData.SummaryRowsBottom.Add(summaryRowItem);
    //}
    //catch { }
}
```

## C# Telerik

SumGroup
GroupSum

```csharp
var Sums = dgvData.Rows.Cast<GridViewRowInfo>()
.Where(row => dbclass.TInt(row.Cells["TypeBudget"].Value) == 1)
 .GroupBy(row => dbclass.TSt(row.Cells["Expenditure"].Value)) // group column
 .Select(g => new { Expenditure = g.Key, Sum = g.Sum(row => dbclass.TDe(row.Cells["RequisitionTotalTHB"].Value)) }); // quantity column

 foreach (var lop in Sums)
 {
     var Total = dbclass.TDe(lop.Sum);
     var Expenditure = dbclass.TSt(lop.Expenditure);

 }
```

![ผลรวมใน GridView (Summary Row / Group Sum)](../../images/273-gridview-summary-row-group-sum-1.png)
