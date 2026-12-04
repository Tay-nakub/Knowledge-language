---
title: "ส่งหลายแถวของ GridView ข้ามหน้าด้วย List"
category: gridview
tags: ["List", "GridViewRowInfo", "ส่งค่าข้ามหน้า"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "row", "บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["2.43"]
---

# ส่งหลายแถวของ GridView ข้ามหน้าด้วย List

```csharp
List<GridViewRowInfo> dgvRow_List = new List<GridViewRowInfo>();
//frm_Finder MS = new frm_Finder(dgvRow_List, "FindItemNumber");
frm_Finder_ItemNo MS = new frm_Finder_ItemNo(dgvRow_List, "FindItemNumber",this.Department);
MS.ShowDialog();
if (dgvRow_List.Count > 0)
{
    txtItemNo.Text = dbclass.TSt(dgvRow_List[0].Cells["ItemNumber"].Value).Trim();
}

//ขารับ
List<GridViewRowInfo> RetDT;
public frm_Finder_ItemNo(List<GridViewRowInfo> RetDT, string Screen,string Department)
{
    InitializeComponent();
    this.RetDT = RetDT;
    Screen_t = Screen;
    this.Department = Department;
    //SetConnection();
    //SetScreen(Screen);
}

----------------------------------------------------------

public List<GridViewRowInfo> dgvRow_List; //ประกาศตัวแปล dgvRow เป็น public เพื่อให้ form อื่นเห็นแล้วเอาตัวแปลไปใช้ได้

dgvRow_List = new List<GridViewRowInfo>();      //สร้าง List ใหม่
dgvRow_List.Clear();   เคลียร์ค่า

//foreach (GridViewRowInfo rowinfo in gvEditCutOff.SelectedRows)
//{
//    dgvRow_List.Add(rowinfo);
//}
//กรณีการใช้ checkbox ใน gridview
foreach (GridViewRowInfo rowinfo in gvEditCutOff.Rows.Where(o => Convert.ToBoolean(o.Cells["Check"].Value)))
{
dgvRow_List.Add(rowinfo);
}

//เรียกใช้อีกตารางหนึ่ง

frm_EditCutOff A = new frm_EditCutOff();
A.ShowDialog();
i = Add_Row_Number();
if (A.dgvRow_List != null)
{
//i++;
foreach (GridViewRowInfo ee in A.dgvRow_List)
{
ITAsset_Add = Convert.ToString(ee.Cells["ITAsset"].Value);

}

}
```
