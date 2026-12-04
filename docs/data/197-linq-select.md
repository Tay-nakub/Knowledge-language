---
title: "LINQ เลือกข้อมูลแบบมีเงื่อนไข (.Select)"
category: data
tags: ["linq", "Select", "condition"]
aliases: ["ดึงข้อมูล", "query", "คิวรี", "ลิงค์"]
languages: ["csharp"]
source_rows: ["3.41"]
---

# LINQ เลือกข้อมูลแบบมีเงื่อนไข (.Select)

```csharp
.Select(

).Select(ab =>

.Select(ab

DataSource แบบมีเงื่อนไข
```

```csharp
                                                                NorthwindDataContext dc = new NorthwindDataContext();
dc.Log = Console.Out;

var query =
    from c in dc.Customers
    where !(from o in dc.Orders
            select o.CustomerID)
           .Contains(c.CustomerID)
    select c;

foreach (var c in query) Console.WriteLine( c );

-----------------------------------------------------------------------
var p = (from c in tablename where !(c.value.ToUpper().Contains("%TEST%"))
        select c.Value).Distinct().ToList()

var excludedIDs = new HashSet<int>(peopleList1.Select(p => p.ID));
var result = peopleList2.Where(p => !excludedIDs.Contains(p.ID));

ตัวอย่าง
cboIncharge.DataSource = null;
var G = (from a in PO.cd.sp_243_002_User_FMS("", "") select a).Where(aa => Convert.ToString(aa.USER_ID) != "toshiharu"
    && Convert.ToString(aa.USER_ID) != "MMC"
    //&& !Convert.ToString(aa.USER_ID).Contains("shipping%")
    //&& !Convert.ToString(aa.USER_ID).Contains("TTTC%")
    && Convert.ToString(aa.SS).Equals("Active")
    && Convert.ToString(aa.USER_ID) != "shipping" && Convert.ToString(aa.USER_ID) != "shipping2"
    && Convert.ToString(aa.USER_ID) != "shipping3" && Convert.ToString(aa.USER_ID) != "TTTC" && Convert.ToString(aa.USER_ID) != "TTTC01"
    //).ToList();
     ).Select(bb => new {Name = bb.USER_ID,Department = bb.Department}).ToList();
if (G.Count > 0)
{
    cboIncharge.DataSource = G;
    cboIncharge.ValueMember = "USER_ID";
    cboIncharge.MultiColumnComboBoxElement.DropDownWidth = 450;
    cboIncharge.MultiColumnComboBoxElement.EditorControl.Columns[0].Width = 40;
    cboIncharge.MultiColumnComboBoxElement.EditorControl.Columns[1].Width = 155;
    cboIncharge.MultiColumnComboBoxElement.EditorControl.Columns[2].Width = 100;
    cboIncharge.MultiColumnComboBoxElement.EditorControl.Columns[6].Width = 100;
    cboIncharge.MultiColumnComboBoxElement.EditorControl.Columns[3].IsVisible = false;
    cboIncharge.MultiColumnComboBoxElement.EditorControl.Columns[4].IsVisible = false;
    cboIncharge.MultiColumnComboBoxElement.EditorControl.Columns[5].IsVisible = false;
    cboIncharge.DropDownSizingMode = SizingMode.UpDownAndRightBottom;
    cboIncharge.DropDownMinSize = new Size(450, 200);
    cboIncharge.Text = "";
    cboIncharge.SelectedIndex = -1;
}
```
