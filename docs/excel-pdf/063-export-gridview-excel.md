---
title: "Export GridView เป็น Excel"
category: excel-pdf
tags: ["export", "excel", "gridview", "hierarchy"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "ส่งออก", "เอ็กเซล", "xlsx", "epplus"]
languages: ["csharp"]
source_rows: ["2.19", "2.115"]
---

# Export GridView เป็น Excel

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Export excel ทั้งแบบ Hierarchy และ ปกติ

```csharp
เป็นการขึ้นถามก่อนที่จะทำการบันทึก ได้ที่ละ gridview
SaveFileDialog dialog = new SaveFileDialog();
dialog.Filter = "Excel File (*.xls)|*.xls";
if (dialog.ShowDialog() == DialogResult.OK)
{
    ExportToExcelML exporter = new ExportToExcelML(this.gvComputerAsset);
    exporter.HiddenRowOption = HiddenOption.DoNotExport;
    exporter.RunExport(dialog.FileName);
    MessageBox.Show("Export Finished");
}

//------------------ตัวอย่างที่ 2 ----------------------------
try
{
    SaveFileDialog dialog = new SaveFileDialog();
    dialog.Filter = "Excel File (*.xls)|*.xls";
    if (dialog.ShowDialog() == DialogResult.OK)
    {
        ExportToExcelML exporter = new ExportToExcelML(this.dgvListSoftware);
        exporter.HiddenRowOption = HiddenOption.DoNotExport;
        exporter.ExportVisualSettings = true;
        exporter.ExportHierarchy = true;
        exporter.RunExport(dialog.FileName);
        //MessageBox.Show("Export Finished");

        try
        {
            this.Cursor = Cursors.WaitCursor;

            RadMessageBox.SetThemeName(this.dgvListSoftware.ThemeName);
            DialogResult dr = RadMessageBox.Show("The data in the grid was exported successfully. Do you want to open the file?", "Export to Excel", MessageBoxButtons.YesNo, RadMessageIcon.Question);
            if (dr == DialogResult.Yes)
            {
                System.Diagnostics.Process.Start(dialog.FileName);//เปิดไฟล์
            }
        }
        catch (IOException ex)
        {
            RadMessageBox.SetThemeName(this.dgvListSoftware.ThemeName);
            RadMessageBox.Show(this, ex.Message, "I/O Error", MessageBoxButtons.OK, RadMessageIcon.Error);
        }
        finally
        {
            this.Cursor = Cursors.Default;
        }
    }
}
catch { }
```

## Export dgv

Export gridview
Export gridview to excel

```csharp
ExportTelerikSpreadSheet(dgvExport, Path.GetTempPath() + FileName, false);

public static List<string> ColNameExcept = new List<string>();
public static List<string> ColNameExcept_Child = new List<string>();
public static bool ExportHierarchy = false;
public static bool DoNotHiddenColumn = true;
public static bool ExportHeaderHeirachy = false;
public static HiddenOption HiddenColumn = HiddenOption.DoNotExport;
public static HiddenOption HiddenRow = HiddenOption.DoNotExport;
public static SummariesOption SummaryExport = SummariesOption.DoNotExport;
public static void ExportTelerikSpreadSheet(RadGridView dgv, string FileName, bool expVisual)
{
    //IL_0391: Unknown result type (might be due to invalid IL or missing references)
    //IL_0398: Expected O, but got Unknown
    GridViewSpreadExport gridViewSpreadExport = new GridViewSpreadExport(dgv);
    gridViewSpreadExport.ExportVisualSettings = expVisual;
    gridViewSpreadExport.ExportHierarchy = ExportHierarchy;
    gridViewSpreadExport.HiddenColumnOption = HiddenColumn;
    gridViewSpreadExport.HiddenRowOption = HiddenRow;
    gridViewSpreadExport.SummariesExportOption = SummaryExport;
    try
    {
        File.Delete(FileName);
    }
    catch
    {
    }

    List<string> list = new List<string>();
    if (dgv.Columns.Where((GridViewDataColumn o) => !o.IsVisible).ToList().Count > 0 && !DoNotHiddenColumn)
    {
        list.AddRange(from o in dgv.Columns
                      where !o.IsVisible
                      select o.Name);
        dgv.Columns.Where((GridViewDataColumn o) => !o.IsVisible).ToList().ForEach(delegate (GridViewDataColumn o)
        {
            o.IsVisible = true;
        });
    }

    if (ColNameExcept.Count > 0)
    {
        foreach (string item in ColNameExcept)
        {
            try
            {
                dgv.Columns[item].IsVisible = false;
            }
            catch
            {
            }
        }
    }

    List<string> list2 = new List<string>();
    if (ExportHierarchy && dgv.MasterTemplate.Templates.Count > 0)
    {
        if (!DoNotHiddenColumn)
        {
            try
            {
                list2.AddRange(from o in dgv.MasterTemplate.Templates[0].Columns
                               where !o.IsVisible
                               select o.Name);
                dgv.MasterTemplate.Templates[0].Columns.Where((GridViewDataColumn o) => !o.IsVisible).ToList().ForEach(delegate (GridViewDataColumn o)
                {
                    o.IsVisible = true;
                });
            }
            catch
            {
            }
        }

        if (ColNameExcept_Child.Count > 0)
        {
            foreach (string item2 in ColNameExcept_Child)
            {
                try
                {
                    dgv.MasterTemplate.Templates[0].Columns[item2].IsVisible = false;
                }
                catch
                {
                }
            }
        }
    }

    bool showColumnHeaders = true;
    if (dgv.MasterTemplate.Templates.Count > 0)
    {
        showColumnHeaders = dgv.MasterTemplate.Templates[0].ShowColumnHeaders;
        dgv.MasterTemplate.Templates[0].ShowColumnHeaders = ExportHeaderHeirachy;
    }

    SpreadExportRenderer exportRenderer = new SpreadExportRenderer();
    gridViewSpreadExport.RunExport(FileName, (ISpreadExportRenderer)exportRenderer);
    if (list.Count > 0)
    {
        foreach (string item3 in list)
        {
            try
            {
                dgv.Columns[item3].IsVisible = false;
            }
            catch
            {
            }
        }
    }

    if (ColNameExcept.Count > 0)
    {
        foreach (string item4 in ColNameExcept)
        {
            try
            {
                dgv.Columns[item4].IsVisible = true;
            }
            catch
            {
            }
        }
    }

    if (ExportHierarchy && list2.Count > 0)
    {
        foreach (string item5 in list2)
        {
            try
            {
                dgv.MasterTemplate.Templates[0].Columns[item5].IsVisible = false;
            }
            catch
            {
            }
        }
    }

    if (ColNameExcept_Child.Count > 0)
    {
        foreach (string item6 in ColNameExcept_Child)
        {
            try
            {
                dgv.MasterTemplate.Templates[0].Columns[item6].IsVisible = true;
            }
            catch
            {
            }
        }
    }

    if (dgv.MasterTemplate.Templates.Count > 0)
    {
        dgv.MasterTemplate.Templates[0].ShowColumnHeaders = showColumnHeaders;
    }
}
```
