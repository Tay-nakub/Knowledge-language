---
title: "จัดกลุ่มหัวคอลัมน์ (ColumnGroupsViewDefinition)"
category: gridview
tags: ["ColumnGroups", "header"]
aliases: ["culumns", "cullom", "group by", "กรุป", "having", "herder", "หัวตาราง"]
languages: ["csharp"]
source_rows: ["2.65"]
---

# จัดกลุ่มหัวคอลัมน์ (ColumnGroupsViewDefinition)

การจัดกรุป herder

```csharp
ColumnGroupsViewDefinition view = new ColumnGroupsViewDefinition();
view.ColumnGroups.Add(new GridViewColumnGroup(""));
view.ColumnGroups.Add(new GridViewColumnGroup("Stock"));
view.ColumnGroups.Add(new GridViewColumnGroup("Winspeed"));
view.ColumnGroups.Add(new GridViewColumnGroup(""));

view.ColumnGroups[0].Rows.Add(new GridViewColumnGroupRow());
view.ColumnGroups[0].Rows[0].Columns.Add(this.dgvComparestock.Columns["No"]);
view.ColumnGroups[0].Rows[0].Columns.Add(this.dgvComparestock.Columns["GoodCode"]);
view.ColumnGroups[0].Rows[0].Columns.Add(this.dgvComparestock.Columns["NextcompNo"]);

view.ColumnGroups[1].Rows.Add(new GridViewColumnGroupRow());
view.ColumnGroups[1].Rows[0].Columns.Add(this.dgvComparestock.Columns["FMS"]);
//view.ColumnGroups[1].Rows[0].Columns.Add(this.dgvComparestock.Columns["Diff"]);

view.ColumnGroups[2].Rows.Add(new GridViewColumnGroupRow());
view.ColumnGroups[2].Rows[0].Columns.Add(this.dgvComparestock.Columns["Stock"]);
view.ColumnGroups[2].Rows[0].Columns.Add(this.dgvComparestock.Columns["Temp"]);
view.ColumnGroups[2].Rows[0].Columns.Add(this.dgvComparestock.Columns["BAL"]);
view.ColumnGroups[2].Rows[0].Columns.Add(this.dgvComparestock.Columns["Stock_Reverse"]);

view.ColumnGroups[3].Rows.Add(new GridViewColumnGroupRow());
view.ColumnGroups[3].Rows[0].Columns.Add(this.dgvComparestock.Columns["Diff"]);

//view.ColumnGroups[3].Rows.Add(new GridViewColumnGroupRow());
//view.ColumnGroups[3].Rows[0].Columns.Add(this.dgvComparestock.Columns["Diff"]);

dgvComparestock.ViewDefinition = view;

foreach (GridViewColumnGroup group in view.ColumnGroups)
{
    foreach (GridViewColumnGroupRow row in group.Rows)
    {
        row.MinHeight = 30; // กำหนดความสูงให้แต่ละแถวในกลุ่ม
    }
}
 // ยอมให้ Header ตัดคำและขยายความสูงอัตโนมัติ
 dgvData.MasterTemplate.ShowHeaderCellButtons = true; // (Option)

 // ปรับความสูงของโซน Header (สำคัญมากเมื่อมีหลายชั้น)
 dgvData.TableElement.TableHeaderHeight = 70; // ปรับตัวเลขตามจำนวนบรรทัดที่ต้องการ

 // บังคับความกว้างของ Row Header ในระดับ ViewElement
 dgvData.GridViewElement.TableElement.RowHeaderColumnWidth = 70;
 // ปรับความสูงของทุกแถวให้เท่ากัน
 this.dgvData.TableElement.RowHeight = 40;  //ความสูงของ Row
 // สำคัญ: สั่งให้ Grid คำนวณ Layout ใหม่
 dgvData.TableElement.Update(GridUINotifyAction.Reset);
```

![จัดกลุ่มหัวคอลัมน์ (ColumnGroupsViewDefinition)](../../images/105-columngroupsviewdefinition-1.png)
