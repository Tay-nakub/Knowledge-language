---
title: "จัดกลุ่มข้อมูลใน GridView (Grouping)"
category: gridview
tags: ["group", "GroupDescriptors"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "group by", "กรุป", "having"]
languages: ["csharp"]
source_rows: ["2.101"]
---

# จัดกลุ่มข้อมูลใน GridView (Grouping)

dgv

```csharp
  this.dgvListApprove.TableElement.GridViewElement.GroupPanelElement.Text = "จัดกลุ่มของข้อมูล";
GroupDescriptor descriptor1 = new GroupDescriptor();
descriptor1.GroupNames.Add("ReqNo", ListSortDirection.Ascending);
//descriptor1.GroupNames.Add("ContactTitle", ListSortDirection.Descending);
this.dgvListApprove.GroupDescriptors.Add(descriptor1);

//ด้านล่างคือ การให้ Group ดังกล่าวเปิดออก (Expand)

dgvListApprove.MasterTemplate.AutoExpandGroups = true;
//dgvListApprove.MasterTemplate.EnableFiltering = true;
dgvListApprove.ShowGroupPanel = true;
dgvListApprove.EnableHotTracking = true;
```
