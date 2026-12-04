---
title: "DataTable: Order by และวนลูป Foreach"
category: data
tags: ["DataTable", "order by", "foreach"]
aliases: ["loop", "while", "cursor", "fetch", "data table", "datable"]
languages: ["csharp"]
source_rows: ["1.4"]
---

# DataTable: Order by และวนลูป Foreach

```csharp
Datatable order by
Foreach

foreach
```

```csharp
                                                                int i = 0;
                                                               string d="";
                                                               foreach (DataRow dr in dataTable.Rows)
                                                               {
                                                                   d = dr["DATE"].ToString();
                                                                   DateTime date = Convert.ToDateTime(d);
                                                                   d = date.ToString("dd/MM/yyyy");
                                                                   dataTable.Rows[i]["DATE"] = d;
                                                                   i++;
                                                               }
     -----------------------------------------
public static DataTable resort(DataTable dt, string colName, string direction)
       {
           DataTable dtOut = null;
           dt.DefaultView.Sort = colName + " " + direction;
           dtOut = dt.DefaultView.ToTable();
           return dtOut;
       }

                                                               หรือ
 //dgvData.DataSource = dt1.DefaultView.Sort = "[Month] ASC,[Around] ASC";

หรือ
foreach (DataRow dr in dt1.Select("", "Month asc"))
{
    //d = dr["DATE"].ToString();
    if (!BaseClass.TSt(dr["Cus_Bill_Start"]).Equals(""))
        Cus_Bill_Start = Convert.ToDateTime(dr["Cus_Bill_Start"].ToString());
    if (!BaseClass.TSt(dr["Cus_Bill_End"]).Equals(""))
        Cus_Bill_End = Convert.ToDateTime(dr["Cus_Bill_End"].ToString());
    if (!BaseClass.TSt(dr["BillingDate_Start"]).Equals(""))
        BillingDate_Start = Convert.ToDateTime(dr["BillingDate_Start"].ToString());
    if (!BaseClass.TSt(dr["BillingDate_End"]).Equals(""))
        BillingDate_End = Convert.ToDateTime(dr["BillingDate_End"].ToString());
    if (!BaseClass.TSt(dr["PaymentDate_Start"]).Equals(""))
        PaymentDate_Start = Convert.ToDateTime(dr["PaymentDate_Start"].ToString());
    if (!BaseClass.TSt(dr["PaymentDate_End"]).Equals(""))
        PaymentDate_End = Convert.ToDateTime(dr["PaymentDate_End"].ToString());

    ia += 1;

    dgvData.Rows.Add(Convert.ToString(ia), dr["Year"].ToString(), dr["Month"].ToString(), dr["Around"].ToString()
            , Cus_Bill_Start, Cus_Bill_End, BillingDate_Start, BillingDate_End, PaymentDate_Start, PaymentDate_End
            , dr["Remark"].ToString(), dr["id"].ToString());
}
```
