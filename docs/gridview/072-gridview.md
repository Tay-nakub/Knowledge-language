---
title: "ใส่สีแถว / เซลล์ใน GridView"
category: gridview
tags: ["color", "ViewCellFormatting", "RowFormatting"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "formatting", "row", "บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["2.28", "2.29", "2.30", "2.77"]
---

# ใส่สีแถว / เซลล์ใน GridView

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## ใส่สี row ใน gridview

```csharp
foreach (GridViewRowInfo rowInfo in gvBorrow.Rows)
{
    if (Convert.ToDateTime(rowInfo.Cells["PlanStartDate"].Value).CompareTo(Convert.ToDateTime(rowInfo.Cells["PlanEndDate"].Value)) > 0)
    {
        rowInfo.Cells["PlanEndDate"].Style.ForeColor = Color.Red;
        rowInfo.Cells["PlanEndDate"].Style.BackColor = Color.MistyRose;
    }
}

foreach (GridViewRowInfo rd in dgvData.Rows)
{
    rd.Cells["No"].Style.DrawFill = true;
    //rd.Cells["No"].Style.GradientStyle = GradientStyles.Solid;
    rd.Cells["No"].Style.CustomizeFill = true;

    rd.Cells["No"].Style.ForeColor = Color.Red;
    rd.Cells["No"].Style.BackColor = Color.MistyRose;
}

-------------------------ใส่สีโดยระบุ column ตอนเปิดหน้าโปรแกรม-----------------------------------
Telerik.WinControls.UI.ConditionalFormattingObject Unrealized_Gain_Account1 = new Telerik.WinControls.UI.ConditionalFormattingObject();
Unrealized_Gain_Account1.CellBackColor = System.Drawing.Color.MistyRose;
//Unrealized_Gain_Account1.CellFont = new System.Drawing.Font("Microsoft Sans Serif", 8.25F);
Unrealized_Gain_Account1.CellForeColor = System.Drawing.Color.Empty;
Unrealized_Gain_Account1.ConditionType = Telerik.WinControls.UI.ConditionTypes.NotEqual;
Unrealized_Gain_Account1.Name = "Unrealized_Gain_AccountCondition";
Unrealized_Gain_Account1.RowBackColor = System.Drawing.Color.Empty;
//Unrealized_Gain_Account1.RowFont = new System.Drawing.Font("Microsoft Sans Serif", 8.25F);
Unrealized_Gain_Account1.RowForeColor = System.Drawing.Color.Empty;
Unrealized_Gain_Account1.TValue1 = "\'\'";
dgvData_Currency.Columns["Unrealized_Gain_Account"].ConditionalFormattingObjectList.Add(Unrealized_Gain_Account1);
---------------------------------------------------------
```

## Grid view เมื่อมีการสร้าง gridview จะทำการเข้า function เสมอ ViewCellFormatting

ใส่สีพื้นหลังให้กับ gridview

```csharp
  private void MasterTemplate_ViewCellFormatting(object sender, CellFormattingEventArgs e)
{
    if (e.CellElement.GetType().Equals(typeof(GridDataCellElement)))
    {
        if (e.Column.Name == "Install")
        {
            e.CellElement.BackColor = Color.Blue;
            //e.CellElement.ForeColor = Color.Red;
        }
        if (e.Column.Name == "UnInstall")
        {
            e.CellElement.BackColor = Color.BlueViolet;
            //e.CellElement.ForeColor = Color.Red;
        }
    }
}

-------------------------------------ใส่สีโดยระบุ ชื่อ ColumnInfo-----------------------------------------
if (e.CellElement.ColumnInfo.Name == "ComName_To")
{
if  ((Convert.ToString(e.CellElement.RowInfo.Cells["ComName_To"].Value)).Equals(""))
{
e.CellElement.DrawFill = true;
e.CellElement.ForeColor = Color.Blue;
e.CellElement.NumberOfColors = 1;
e.CellElement.BackColor = Color.GreenYellow;
}
else
{
e.CellElement.DrawFill = true;
e.CellElement.ForeColor = Color.Red;
e.CellElement.NumberOfColors = 1;
e.CellElement.BackColor = Color.Azure;
}
}

หรือ ใส่สีโดยระบุ ชื่อ ColumnInfo-----------------------------------------
private void dgvDataQC_ViewCellFormatting(object sender, CellFormattingEventArgs e)
{
    if (e.CellElement.ColumnInfo.Name == "dgvStatus")
    {
        if ((Convert.ToString(e.Row.Cells["dgvQA_Approve_Status"].Value)).Equals("1"))
        {
            e.CellElement.DrawFill = true;
            e.CellElement.ForeColor = Color.Black;
            e.CellElement.NumberOfColors = 1;
            e.CellElement.BackColor = Color.Plum;
        }
        else if ((Convert.ToString(e.Row.Cells["dgvQA_Approve_Status"].Value)).Equals("2"))
        {

            e.CellElement.DrawFill = true;
            e.CellElement.ForeColor = Color.Black;
            e.CellElement.NumberOfColors = 1;
            e.CellElement.BackColor = Color.Green;
        }
        else
        {
            e.CellElement.ResetValue(LightVisualElement.BackColorProperty, ValueResetFlags.Local);
            e.CellElement.ResetValue(LightVisualElement.GradientStyleProperty, ValueResetFlags.Local);
            e.CellElement.ResetValue(LightVisualElement.DrawFillProperty, ValueResetFlags.Local);
e.CellElement.BackColor = Color.Empty;
}
           }
           else
           {
               e.CellElement.ResetValue(LightVisualElement.BackColorProperty, ValueResetFlags.Local);
               e.CellElement.ResetValue(LightVisualElement.GradientStyleProperty, ValueResetFlags.Local);
               e.CellElement.ResetValue(LightVisualElement.DrawFillProperty, ValueResetFlags.Local);
          e.CellElement.BackColor = Color.Empty;
}
       }

-------------ใส่สีทั้ง Row-----------------------------------------------------
private void MasterTemplate_RowFormatting(object sender, RowFormattingEventArgs e)
{
    try
    {
        if (!Convert.ToString(e.RowElement.RowInfo.Cells["dgvPriceAgain"].Value).Equals(""))
        {
            e.RowElement.DrawFill = true;
            e.RowElement.GradientStyle = GradientStyles.Solid;
            e.RowElement.BackColor = Color.MistyRose;
        }
        else
        {
e.RowElement.BackColor = Color.Empty;
            e.RowElement.ResetValue(LightVisualElement.BackColorProperty, ValueResetFlags.Local);
            e.RowElement.ResetValue(LightVisualElement.GradientStyleProperty, ValueResetFlags.Local);
            e.RowElement.ResetValue(LightVisualElement.DrawFillProperty, ValueResetFlags.Local);
        }
    }
    catch { }
}

---------------------------------------------------------

http://www.telerik.com/help/winforms/gridview-cells-formatting-cells.html
```

```csharp
  private void MasterTemplate_CellEndEdit(object sender, GridViewCellEventArgs e)
{
    try
    {
        if (e.RowIndex >= 0)
        {

            try
            {
                if (!mainClass.mainClass.TSt(dgvData.Rows[e.RowIndex].Cells["dgvConfirmDate"].Value).Equals("")
                    && !mainClass.mainClass.TSt(dgvData.Rows[e.RowIndex].Cells["dgvRevisedDate"].Value).Equals("")
                    )
                {
                    DateTime date1 = Convert.ToDateTime(dgvData.Rows[e.RowIndex].Cells["dgvConfirmDate"].Value);
                    DateTime date2 = Convert.ToDateTime(dgvData.Rows[e.RowIndex].Cells["dgvRevisedDate"].Value);
                    int result = DateTime.Compare(date1, date2);
                    //string relationship;
                    if (result < 0)
                    {
                        dgvData.Rows[e.RowIndex].Cells["dgvConfirmDate"].Style.BackColor = Color.MistyRose;
                        dgvData.Rows[e.RowIndex].Cells["dgvConfirmDate"].Style.GradientStyle = GradientStyles.Solid;
                        dgvData.Rows[e.RowIndex].Cells["dgvConfirmDate"].Style.DrawFill = true;
                    }
                    else
                    {

                        dgvData.Rows[e.RowIndex].Cells["dgvConfirmDate"].Style.ResetValue(LightVisualElement.BackColorProperty, ValueResetFlags.Local);
                        dgvData.Rows[e.RowIndex].Cells["dgvConfirmDate"].Style.ResetValue(LightVisualElement.GradientStyleProperty, ValueResetFlags.Local);
                        dgvData.Rows[e.RowIndex].Cells["dgvConfirmDate"].Style.ResetValue(LightVisualElement.DrawFillProperty, ValueResetFlags.Local);
                    }
                }
                else
                {
e.RowElement.BackColor = Color.Empty;
                    e.RowElement.ResetValue(LightVisualElement.BackColorProperty, ValueResetFlags.Local);
                    e.RowElement.ResetValue(LightVisualElement.GradientStyleProperty, ValueResetFlags.Local);
                    e.RowElement.ResetValue(LightVisualElement.DrawFillProperty, ValueResetFlags.Local);
                }
            }
            catch { }

        }
    }
    catch { }
}
```

## ใส่สี Gridview

```csharp
if (e.CellElement.ColumnInfo.Name == "Check")
{
    e.CellElement.DrawFill = true;
    e.CellElement.ForeColor = Color.Blue;
    e.CellElement.NumberOfColors = 1;
    e.CellElement.BackColor = Color.LavenderBlush;
}
```
