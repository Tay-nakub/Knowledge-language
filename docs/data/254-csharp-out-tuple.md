---
title: "C# คืนค่ามากกว่า 1 ค่า (out / Tuple)"
category: data
tags: ["return", "out", "tuple"]
aliases: []
languages: ["csharp"]
source_rows: ["3.100"]
---

# C# คืนค่ามากกว่า 1 ค่า (out / Tuple)

```csharp
Return value มากกว่า 1 ตัว
```

```csharp
bool re = true;
string re_unit = "";
var result = check_UnitBuy(dbclass.TSt(rowInfo.Cells["dgvItemNo"].Value), dbclass.TSt(rowInfo.Cells["dgvUnit"].Value));
//Console.WriteLine(result.Item1);
//Console.WriteLine(result.Item2);
re = result.Item1;
re_unit = result.Item2;
if(re==false)
{
    message += "- “[Unit Buy] ItemNo : ” " + dbclass.TSt(rowInfo.Cells["dgvItemNo"].Value) + "Unit Buy old : "+ re_unit +"Unit Buy New : "+ dbclass.TSt(rowInfo.Cells["dgvUnit"].Value) + ". \n";
}

private Tuple<bool, string> check_UnitBuy(string ItemNo,string Unit)
{
    bool re = true;
    string re_Unit = "";
    using (var getDb = new dbStoreClass.DataClasses1DataContext(ConnectDB.ConnectDB.dbconnection))
    {
        var G = (from ix in getDb.A132_Select_Item_2(0, ItemNo, "", "", "", "", "", "", 2) select ix).ToList();//.OrderBy(c => c.PRNo).ToList();
        if (G.Count > 0)
        {
            if (Unit.ToUpper() != dbclass.TSt(G.FirstOrDefault().UnitBuy_M).ToUpper())
                re = false;
        }
    }
         return Tuple.Create(re, re_Unit);
}
```
