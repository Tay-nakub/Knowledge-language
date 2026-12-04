---
title: "Order by ด้วย LINQ"
category: data
tags: ["linq", "order by"]
aliases: ["ลิงค์"]
languages: ["csharp"]
source_rows: ["2.99", "2.100"]
---

# Order by ด้วย LINQ

Linq

```csharp
var G = (from a in GetData.sp_243_PD_PurchaseDetail_Contract(0, cboVenderID.Text, cboCustomerID.Text, ddlType.Text, txtBrand_NameID.Text, "id") select a).OrderByDescending(c => c.ID);
id = Convert.ToString(G.FirstOrDefault().ID);

หรือ
var G = (from a in GetData.sp_243_PD_PurchaseDetailSelect_CustomerID("", "True") select a).OrderBy(o => o.id).ToList();
if (G.Count > 0)
```

```csharp
private DataTable GetDt()
{
    DataTable dt1 = new DataTable();
    dt1.Columns.Add(new DataColumn("compNo", typeof(string)));
    dt1.Columns.Add(new DataColumn("CSTM", typeof(string)));
    dt1.Columns.Add(new DataColumn("ToolNo", typeof(string)));
    dt1.Columns.Add(new DataColumn("ShelfNo", typeof(string)));
    dt1.Columns.Add(new DataColumn("StockType", typeof(string)));
    dt1.Columns.Add(new DataColumn("Wording", typeof(string)));
    dt1.Columns.Add(new DataColumn("ReplacecompNo_sup", typeof(string)));
    dt1.Columns.Add(new DataColumn("CSTM_sup", typeof(string)));
    dt1.Columns.Add(new DataColumn("ToolNo_sup", typeof(string)));
    dt1.Columns.Add(new DataColumn("ShelfNo_sup", typeof(string)));
    dt1.Columns.Add(new DataColumn("StockType_sup", typeof(string)));
    dt1.Columns.Add(new DataColumn("Wording_sup", typeof(string)));

    return dt1;
}
private void btnprintall_Click(object sender, EventArgs e)
{
    try
    {
        DataTable DT = GetDt();

        foreach (GridViewRowInfo rowInfo in radGridView1.Rows)//datagridview save ที่ละแถว
        {
            Boolean C = Convert.ToBoolean(rowInfo.Cells["C"].Value);
            if (C)
            {
                string compNo = ClassLibrary.BaseClass.TSt(rowInfo.Cells["compNo"].Value);
                string CSTM = ClassLibrary.BaseClass.TSt(rowInfo.Cells["CSTM"].Value);
                string ToolNo = ClassLibrary.BaseClass.TSt(rowInfo.Cells["ToolNo"].Value);
                string ShelfNo = ClassLibrary.BaseClass.TSt(rowInfo.Cells["ShelfNo"].Value);
                string StockType = ClassLibrary.BaseClass.TSt(rowInfo.Cells["StockType"].Value);
                string Wording = ClassLibrary.BaseClass.TSt(rowInfo.Cells["Wording"].Value);
                string ReplacecompNo_sup = ClassLibrary.BaseClass.TSt(rowInfo.Cells["ReplacecompNo_sup"].Value);
                string CSTM_sup = ClassLibrary.BaseClass.TSt(rowInfo.Cells["CSTM_sup"].Value);
                string ToolNo_sup = ClassLibrary.BaseClass.TSt(rowInfo.Cells["ToolNo_sup"].Value);
                string ShelfNo_sup = ClassLibrary.BaseClass.TSt(rowInfo.Cells["ShelfNo_sup"].Value);
                string StockType_sup = ClassLibrary.BaseClass.TSt(rowInfo.Cells["StockType_sup"].Value);
                string Wording_sup = ClassLibrary.BaseClass.TSt(rowInfo.Cells["Wording_sup"].Value);
                DT.Rows.Add(compNo,CSTM,ToolNo,ShelfNo,StockType,Wording,ReplacecompNo_sup,CSTM_sup,ToolNo_sup,ShelfNo_sup,StockType_sup,Wording_sup);

            }
        }

    }
    catch { }
}
```
