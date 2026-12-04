---
title: "DropDownList ใน GridView"
category: gridview
tags: ["ddl", "dropdown", "ComboBoxColumn"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "combobox", "compobox", "combo", "raddropdown", "ดรอปดาวน์"]
languages: ["csharp"]
source_rows: ["2.33"]
---

# DropDownList ใน GridView

```csharp
var G = (from a in GetData.sp_1000_Select_Master_IT_Group() select a).ToList();
ddlGroupIT.DisplayMember = "GroupMasterIT";
ddlGroupIT.DataSource = G;

//ค่าแรกจะเป็นค่าว่าง

var G = (from a in GetData.SP_Req_2000_MasterBorrow_select_Group(1) select a).ToList();

ddlGroup.DataSource = G;
ddlGroup.DisplayMember = "NameMaster";
ddlGroup.Text = "";

ddlGroupMaster.Items.Add("");//การ add ค่าเข้าไปต่อท้าย
```
