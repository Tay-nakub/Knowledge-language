---
title: "Export Excel ด้วย EPPlus"
category: excel-pdf
tags: ["EPPlus", "export", "excel"]
aliases: ["ส่งออก", "เอ็กเซล", "xlsx"]
languages: ["csharp"]
source_rows: ["3.71"]
---

# Export Excel ด้วย EPPlus

Export excel

```csharp
if (ddYear.Text != "")
{
    if (ddPeriod.Text != "")
    {
        string sourcefile = "";
        string descfile = "";
        SaveFileDialog dialog = new SaveFileDialog();
        dialog.Filter = "xlsx File (*.xlsx)|*.xlsx";
        if (dialog.ShowDialog() == DialogResult.OK)
        {
            try
            {
                var DataRM = (from ix in dbclass.getDb.Sp_rpt_001_00_01_RMForPlan(ddYear.Text, ddPeriod.Text) select ix).ToList();
                var DataRMPivot = (from ix in dbclass.getDb.Sp_rpt_001_00_02_RMForPlan_Pivot(ddYear.Text, ddPeriod.Text) select ix).ToList();
                var DataRoyalty = (from ix in dbclass.getDb.Sp_rpt_001_00_03_RoyaltyForPlan(ddYear.Text, ddPeriod.Text) select ix).ToList();
                var DataRoyaltyPivot = (from ix in dbclass.getDb.Sp_rpt_001_00_04_RoyaltyForPlan_Pivot(ddYear.Text, ddPeriod.Text) select ix).ToList();

                sourcefile = System.AppDomain.CurrentDomain.BaseDirectory + "\\FILESERVER\\ExportRoyaltyForPlan.xlsx";
                descfile = dialog.FileName;
                System.IO.File.Copy(sourcefile, descfile, true);

                File.Copy(sourcefile, descfile, true);

                //excel
                using (var package = new ExcelPackage(new FileInfo(descfile)))
                {
                    var ws_rm = package.Workbook.Worksheets[1];
                    ws_rm.Cells[2, 1].LoadFromCollection(DataRM, false);

                    var ws_rmpivot = package.Workbook.Worksheets[2];
                    ws_rmpivot.Cells[2, 1].LoadFromCollection(DataRMPivot, false);

                    var ws_royalty = package.Workbook.Worksheets[3];
                    ws_royalty.Cells[2, 1].LoadFromCollection(DataRoyalty, false);

                    var ws_royaltypivot = package.Workbook.Worksheets[4];
                    ws_royaltypivot.Cells[2, 1].LoadFromCollection(DataRoyaltyPivot, false);

                    var ws_OH = package.Workbook.Worksheets[5];
                    ws_OH.Cells[3,2].Value = dbclass.getDb.fn_rpt_002_DataBudget_RatioOH_SumByDivision(ddYear.Text, ddPeriod.Text, "INDIRECT").Value;
                    ws_OH.Cells[4, 2].Value = dbclass.getDb.fn_rpt_002_DataBudget_RatioOH_SumByDivision(ddYear.Text, ddPeriod.Text, "DIRECT").Value;
                    ws_OH.Cells[5, 2].Value = dbclass.getDb.fn_rpt_002_DataBudget_RatioOH_SumRMForPlan(ddYear.Text, ddPeriod.Text).Value;
                    ws_OH.Cells[6, 2].Value = dbclass.getDb.fn_rpt_002_04_DataBudget_RatioOH(ddYear.Text, ddPeriod.Text).Value;

                    var ws_SGA = package.Workbook.Worksheets[6];
                    ws_SGA.Cells[3, 2].Value = dbclass.getDb.fn_rpt_002_DataBudget_RatioOH_SumByDivision(ddYear.Text, ddPeriod.Text, "SG&A").Value;
                    ws_SGA.Cells[4, 2].Value = dbclass.getDb.fn_rpt_002_DataBudget_RatioSGA_SumDivisionType2(ddYear.Text, ddPeriod.Text, "SG&A", "ROYALTY").Value;
                    ws_SGA.Cells[5, 2].Value = dbclass.getDb.fn_rpt_002_DataBudget_RatioSGA_SumDataSale(ddYear.Text, ddPeriod.Text).Value;
                    ws_SGA.Cells[6, 2].Value = dbclass.getDb.fn_rpt_002_05_DataBudget_RatioSGA(ddYear.Text, ddPeriod.Text).Value;

                    package.Save();
                }

                dbclass.Info("Export Data to complete.");

                System.Diagnostics.Process.Start(descfile);
            }
            catch (Exception ex) { dbclass.Error(ex.Message); dbclass.getDb.A00_ErrorLog(this.Name, ex.ToString(), ConnectDB.ConnectDB.user); }
            finally
            {
                this.Cursor = Cursors.Default;
            }
        }
    }
    else
    {
        dbclass.Warning("Please, Select Period");
    }
}
else
{
    dbclass.Warning("Please, Select Year");
}

//-----------------------------------------------หรือ----------------------------------------------------------------
var G = (from a in GetData.sp_243_PS_030_001_Service_Mail(User) select a).ToList();
string date = DateTime.Now.ToString("MM/dd/yyyy");
if (G.Count > 0)
{
    re = true;
    //excel
    using (var package = new ExcelPackage(new FileInfo(LocationFile)))
    {
        var ws_rm = package.Workbook.Worksheets[1];

        ws_rm.Cells[3, 2].LoadFromCollection(G, false);
        ws_rm.Cells[1, 13].Value = date;

        package.Save();
    }
}

------------------------------หรือ------------------------------------------------
var D3 = (from x in dbclass.getDb.Sp_rpt_003_Cost_Center_06(ConnectDB.ConnectDB.user, ConnectDB.ConnectDB.YYYY, ConnectDB.ConnectDB.Around, dbclass.TSt(GG), ddPartNoForm.Text.Trim(), ddBOM.Text.Trim()) select x).ToList();
if (D3.Count > 0)
{
    //ได้ Queue มา ส่งเข้า exec
    string d = dbclass.TSt(D3.FirstOrDefault().Data);

    d = d.Replace("\r", " ");
    d = d.Replace("\n", " ");
    d = d.Replace("\t", " ");

    LoadData_comp(d);

    if (tempa.Rows.Count >= 1)
    {
        //excel
        using (var package = new ExcelPackage(new FileInfo(dfile)))
        {
            var ws_rm = package.Workbook.Worksheets[1];
            ws_rm.Cells[Row, col].LoadFromDataTable(tempa, true, OfficeOpenXml.Table.TableStyles.Light11);  //true คือ เอาหัว Herder ด้วย

            //OfficeOpenXml.Table.TableStyles.Medium10  แดง
            //OfficeOpenXml.Table.TableStyles.Medium11  ฟ้าเค้ม
            //OfficeOpenXml.Table.TableStyles.Medium12  เขียว
            //OfficeOpenXml.Table.TableStyles.Medium13  ดำ
            //OfficeOpenXml.Table.TableStyles.Medium13  ฟ้าดำ
            //OfficeOpenXml.Table.TableStyles.Medium16  แดงดำ
            //OfficeOpenXml.Table.TableStyles.Medium19  ม่วงดำ

            package.Save();
        }

        Row_temp = tempa.Rows.Count + 2;
        Row = Row + Row_temp;

    }
}
```
