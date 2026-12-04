---
title: "จัดกลุ่มข้อมูลใน DataTable (Group)"
category: data
tags: ["DataTable", "group by", "linq"]
aliases: ["กรุป", "having", "ลิงค์", "data table", "datable"]
languages: ["csharp"]
source_rows: ["3.115"]
---

# จัดกลุ่มข้อมูลใน DataTable (Group)

Group data

```csharp
private DataTable Getdt_Data()
{
    DataTable dt = new DataTable();
    dt.Columns.Add("No");
    dt.Columns.Add("PlanningNo");
    dt.Columns.Add("PartNo");
    dt.Columns.Add("PartName");
    dt.Columns.Add("TAGID");
    dt.Columns.Add("ID");
    dt.Columns.Add("Qty");
    dt.Columns.Add("ProductionDate_2");
    dt.Columns.Add("TAGQty_2");
    return dt;
}

var dt_temp = dt_Data;

DataTable dtFinal = dt_temp.AsEnumerable()
// .GroupBy(r => r["Id"])
 .GroupBy(r => new { ProductionDate_2 = r["ProductionDate_2"], PartNo = r["PartNo"] })
 .Select(x =>
 {
     var row = dt_temp.NewRow();
     //row["Id"] = x.Key;
     row["Qty"] = x.Sum(r => Convert.ToInt32(r["Qty"]));
     //row["TAGQty_2"] = x.Sum(r => Convert.ToInt32(r["TAGQty_2"]));
     row["TAGQty_2"] = x.FirstOrDefault().Field<string>("TAGQty_2");
     row["PartNo"] = x.FirstOrDefault().Field<string>("PartNo");
     row["ProductionDate_2"] = x.FirstOrDefault().Field<string>("ProductionDate_2");
     row["PlanningNo"] = x.FirstOrDefault().Field<string>("PlanningNo");
     return row;
 }).CopyToDataTable();
 Console.WriteLine("result3:" + dtFinal.Rows.Count.ToString());

 foreach (DataRow dr in dtFinal.Rows)
 {
     Console.WriteLine("PlanningNo:" + MasterClass.TSt(dr["PlanningNo"]));
     Console.WriteLine("PartNo:" + MasterClass.TSt(dr["PartNo"]));
     Console.WriteLine("ProductionDate_2:" + MasterClass.TSt(dr["ProductionDate_2"]));

     Console.WriteLine("TAGQty:" + MasterClass.TSt(dr["TAGQty_2"]));
     Console.WriteLine("SumGroupQty:" + MasterClass.TSt(dr["Qty"]));
     SumQty += MasterClass.TDe(dr["Qty"]);

     Console.WriteLine("");

     }
 Console.WriteLine("Total SumQty:" + SumQty.ToString());
```
