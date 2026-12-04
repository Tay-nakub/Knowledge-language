---
title: "Checkbox ใน GridView: ใส่สีและขยายขนาด"
category: gridview
tags: ["checkbox", "color"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "formatting", "เช็คบ็อกซ์", "cball", "select all"]
languages: ["csharp"]
source_rows: ["3.113", "3.114"]
---

# Checkbox ใน GridView: ใส่สีและขยายขนาด

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การใส่สี Checkbox gridview

```csharp
   this.dgvData.TableElement.RowHeight = 35;  //ความสูงของ Row

StarShape shape = new StarShape();
private void dgvData_ViewCellFormatting(object sender, CellFormattingEventArgs e)
{
    try
    {

        GridCheckBoxCellElement checkBoxCell = e.CellElement as GridCheckBoxCellElement;
        if (checkBoxCell != null)
        {
            RadCheckBoxEditorElement el = checkBoxCell.Children[0] as RadCheckBoxEditorElement;
            el.Checkmark.CheckElement.UseFixedCheckSize = false;
            el.Checkmark.CheckElement.MinSize = new Size(40, 30);
            #region รูปดาว
            //RadCheckBoxEditor editor = checkBoxCell.Editor as RadCheckBoxEditor;
            //RadCheckBoxEditorElement el = editor.EditorElement as RadCheckBoxEditorElement;
            //el.Checkmark.Shape = shape;
            #endregion

            if (el.CheckState == Telerik.WinControls.Enumerations.ToggleState.On)
            {
                el.Checkmark.Fill.BackColor = Color.Green;

                el.Checkmark.CheckElement.ResetValue(LightVisualElement.BackColorProperty, ValueResetFlags.Local);
                el.Checkmark.CheckElement.ResetValue(LightVisualElement.NumberOfColorsProperty, ValueResetFlags.Local);
                el.Checkmark.CheckElement.ResetValue(LightVisualElement.GradientStyleProperty, ValueResetFlags.Local);
                el.Checkmark.CheckElement.ResetValue(LightVisualElement.ForeColorProperty, ValueResetFlags.Local);
            }
            else if (el.CheckState == Telerik.WinControls.Enumerations.ToggleState.Off)
            {
                el.Checkmark.Fill.BackColor = Color.Red;

                el.Checkmark.CheckElement.ResetValue(LightVisualElement.BackColorProperty, ValueResetFlags.Local);
                el.Checkmark.CheckElement.ResetValue(LightVisualElement.NumberOfColorsProperty, ValueResetFlags.Local);
                el.Checkmark.CheckElement.ResetValue(LightVisualElement.GradientStyleProperty, ValueResetFlags.Local);
                el.Checkmark.CheckElement.ResetValue(LightVisualElement.ForeColorProperty, ValueResetFlags.Local);
            }
            else
            {
                el.Checkmark.Fill.ResetValue(LightVisualElement.BackColorProperty, ValueResetFlags.Local);

                el.Checkmark.CheckElement.BackColor = Color.Black;
                el.Checkmark.CheckElement.NumberOfColors = 1;
                el.Checkmark.CheckElement.GradientStyle = GradientStyles.Solid;
                el.Checkmark.CheckElement.ForeColor = Color.Transparent;
            }
        }
    }
    catch { }
}
```

![Checkbox ใน GridView: ใส่สีและขยายขนาด](../../images/266-checkbox-gridview-1.png)

## การทำให้ช่อง Checkbox gridview ใหญ่ขึ้น

```csharp
ใส่ตอน load From
dgvData.TableElement.RowHeaderColumnWidth = 60;  //กำหนดความกว้างคอลัม
this.dgvData.TableElement.RowHeight = 30;
dgvData.AutoGenerateColumns = false;

private void MasterTemplate_ViewCellFormatting(object sender, CellFormattingEventArgs e)
{
    try
    {

        #region checkBoxCell

        GridCheckBoxCellElement checkBoxCell = e.CellElement as GridCheckBoxCellElement;
        if (checkBoxCell != null)
        {
            //GridCheckBoxCellElement checkBoxCell = e.CellElement as GridCheckBoxCellElement;

            //if (checkBoxCell == null)
            //    return;

            RadCheckBoxEditorElement el =
                checkBoxCell.Children[0] as RadCheckBoxEditorElement;

            if (el == null)
                return;

            // เปิด fixed size
            el.Checkmark.CheckElement.UseFixedCheckSize = false;

            // ขนาด checkbox
            el.Checkmark.CheckElement.MinSize = new Size(30, 30);

            // optional
            el.Checkmark.CheckElement.StretchHorizontally = false;
            el.Checkmark.CheckElement.StretchVertically = false;

        }

        #endregion

    }
    catch (Exception ex) { MessageBox.Show(ex.Message); }

     }
```
