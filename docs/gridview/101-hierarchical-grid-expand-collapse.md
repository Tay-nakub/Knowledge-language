---
title: "Hierarchical Grid (ตารางแม่-ลูก) และปุ่ม Expand/Collapse ทั้งหมด"
category: gridview
tags: ["hierarchy", "ChildRows", "expand", "collapse"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "button", "radbutton"]
languages: ["csharp"]
source_rows: ["2.58", "2.59"]
---

# Hierarchical Grid (ตารางแม่-ลูก) และปุ่ม Expand/Collapse ทั้งหมด

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การใช้ Hierarchical Grid

```csharp
//เพิ่มข้อมูลใน gridview
var G = (from a in GetData.SP_1051_Master_ListSW(1,"") select a).ToList();
//dgvListSoftware.DataSource = G;
if (G.Count > 0)
{
    int IDSW = 0;
    foreach (var GG in G)
    {
        IDSW = Convert.ToInt32(GG.ID);
        string Name = Convert.ToString(GG.Name);
        string Qty = Convert.ToString(GG.Qty);
        string Used = Convert.ToString(GG.Used);
        Boolean DefaultSW = Convert.ToBoolean(GG.DefaultSW);
        Boolean Unlimited = Convert.ToBoolean(GG.Unlimited);
        string Remark = Convert.ToString(GG.Remark);
        string Status = Convert.ToString(GG.Status);
        string UserList = "";
        Boolean ReportList = Convert.ToBoolean(GG.ReportList);

        dgvListSoftware.Rows.Add("", Name, Qty, Used, DefaultSW, Unlimited, Remark, Status, UserList, IDSW, ReportList, IDSW);

        var V = (from a in GetData.SP_1051_MasterSW_select(IDSW) select a).ToList();
        if (V.Count > 0)
        {
            foreach (var VV in V)
            {
                gridViewTemplate1.Rows.Add(VV.ID, VV.ITAsset, VV.AccNo, VV.Name, VV.Qty, VV.Price, IDSW);
            }
        }

    }
}

//กำหนดความสัมพันธ์
private void Relation()
{
    //การ add columns แบบ button คลิก--------------------------
    //gridViewTemplate1.Columns.Insert(1, new GridViewCommandColumn
    //    {
    //        DefaultText = "Del",
    //        UseDefaultText = true,
    //        TextAlignment = ContentAlignment.BottomCenter,
    //        Name = "dgvDel",
    //        HeaderText = "Del",
    //        FieldName = "Del",
    //        Width = 100
    //    });
    //-------------กำหนดความกว้างของ Columns-----------
    gridViewTemplate1.Columns["ID"].Width = 50;
    gridViewTemplate1.Columns["ITAsset"].Width = 70;
    gridViewTemplate1.Columns["AccNo"].Width = 100;
    gridViewTemplate1.Columns["Name"].Width = 350;
    gridViewTemplate1.Columns["Qty"].Width = 50;
    gridViewTemplate1.Columns["Price"].Width = 100;
    //-------------กำหนดความกว้างของ Columns-----------
    dgvListSoftware.ChildViewExpanding += new ChildViewExpandingEventHandler(dgvListSoftware_ChildViewExpanding);
    GridViewRelation GR = new GridViewRelation(dgvListSoftware.MasterTemplate, gridViewTemplate1);
    GR.RelationName = "AA";
    GR.ParentColumnNames.Add("IDSW");
    GR.ChildColumnNames.Add("IDSW");
    dgvListSoftware.MasterTemplate.Relations.Add(GR);
}

//กำหนด ค่าเริ่มต้นกรอบตัวลูก
private void dgvListSoftware_ViewCellFormatting(object sender, CellFormattingEventArgs e)
{
    try
    {
        if (e.CellElement is GridGroupExpanderCellElement)
        {
            ((GridGroupExpanderCellElement)e.CellElement).Expander.SignStyle = SignStyles.PlusMinus;
            ((GridGroupExpanderCellElement)e.CellElement).Expander.DrawSignFill = true;
            ((GridGroupExpanderCellElement)e.CellElement).Expander.DrawSignBorder = true;
            ((GridGroupExpanderCellElement)e.CellElement).Expander.SignBackColor = Color.LightBlue;
            ((GridGroupExpanderCellElement)e.CellElement).Expander.SignBackColor2 = Color.LightBlue;
            ((GridGroupExpanderCellElement)e.CellElement).Expander.SignBackColor3 = Color.LightBlue;
            ((GridGroupExpanderCellElement)e.CellElement).Expander.SignBackColor4 = Color.LightBlue;

        }
    }
    catch { }
}

private bool IsExpandable(GridViewRowInfo rowInfo)
{
    //throw new NotImplementedException();
    if (rowInfo.ChildRows != null && rowInfo.ChildRows.Count > 0)
        return true;
    return false;
}

private void dgvListSoftware_ChildViewExpanding(object sender, ChildViewExpandingEventArgs e)
{
    e.Cancel = !IsExpandable(e.ParentRow);
}
```

## การใช้ Hierarchical Grid

การใช้ปุ่ม ให้ Explan ทั้งหมด และ Collapse ทั้งหมด

```csharp
bool Expand_SS = false;
private void btnExplain_Click(object sender, EventArgs e)
{
    ExpandAllRows_2(dgvData, Expand_SS);
    //ExpandAllRows(gridViewTemplate1, true);

    if (Expand_SS.Equals(true))
    {
        btnExpanded.Text = "    Collapse";
        Expand_SS = false;
    }
    else
    {
        btnExpanded.Text = "    Expanded";
        Expand_SS = true;
    }
}
private void ExpandAllRows_2(RadGridView template, bool expanded)
{
    foreach (GridViewRowInfo row in template.Rows)
    {
        row.IsExpanded = expanded;
        //string Item = dbclass.TSt(row.Cells["dgvComponent"].Value).Trim();
        //if (Item.Length >= 2)
        //{
        //    if (!Item.Substring(0, 2).Equals("DL"))
        //        row.IsExpanded = expanded;
        //}
    }
    if (template.Templates.Count > 0)
    {
        foreach (GridViewTemplate childTemplate in template.Templates)
        {
            ExpandAllRows(childTemplate, true);
        }
    }
}
private void ExpandAllRows(GridViewTemplate template, bool expanded)
{
    foreach (GridViewRowInfo row in template.Rows)
    {
        row.IsExpanded = expanded;

        //string Item = dbclass.TSt(row.Cells["dgvComponent"].Value);
        //if (!Item.Equals("") && !Item.Substring(0, 2).Equals("DL"))
        //    row.IsExpanded = expanded;
    }
    if (template.Templates.Count > 0)
    {
        foreach (GridViewTemplate childTemplate in template.Templates)
        {
            ExpandAllRows(childTemplate, true);
        }
    }
}
```
