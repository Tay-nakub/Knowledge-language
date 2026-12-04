---
title: "แปลง Excel เป็น PDF"
category: excel-pdf
tags: ["excel", "pdf", "convert"]
aliases: ["export", "ส่งออก", "เอ็กเซล", "xlsx", "epplus", "พีดีเอฟ"]
languages: ["csharp"]
source_rows: ["3.80", "3.82"]
---

# แปลง Excel เป็น PDF

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Export excel to pdf

```csharp
    public bool ExportWorkbookToPdf(string FileOpen, string outputPath)
{
    // If either required string is null or empty, stop and bail out
    if (string.IsNullOrEmpty(FileOpen) || string.IsNullOrEmpty(outputPath))
    {
        return false;
    }

    // Create COM Objects
    Microsoft.Office.Interop.Excel.Application excelApplication;
    Microsoft.Office.Interop.Excel.Workbook excelWorkbook;

    // Create new instance of Excel
    excelApplication = new Microsoft.Office.Interop.Excel.Application();

    // Make the process invisible to the user
    excelApplication.ScreenUpdating = false;

    // Make the process silent
    excelApplication.DisplayAlerts = false;

    // Open the workbook that you wish to export to PDF
    excelWorkbook = excelApplication.Workbooks.Open(FileOpen);

    // If the workbook failed to open, stop, clean up, and bail out
    if (excelWorkbook == null)
    {
        excelApplication.Quit();

        excelApplication = null;
        excelWorkbook = null;

        return false;
    }

    var exportSuccessful = true;
    try
    {
        // Call Excel's native export function (valid in Office 2007 and Office 2010, AFAIK)
        excelWorkbook.ExportAsFixedFormat(Microsoft.Office.Interop.Excel.XlFixedFormatType.xlTypePDF, outputPath);
    }
    catch (System.Exception ex)
    {
        // Mark the export as failed for the return value...
        exportSuccessful = false;

        // Do something with any exceptions here, if you wish...
        // MessageBox.Show...
    }
    finally
    {
        // Close the workbook, quit the Excel, and clean up regardless of the results...
        excelWorkbook.Close();
        excelApplication.Quit();

        excelApplication = null;
        excelWorkbook = null;
//ไว้สำหรับไม่ยอมตัด Process backend
        try
        {
            System.Diagnostics.Process[] process = System.Diagnostics.Process.GetProcessesByName("Excel");
            foreach (System.Diagnostics.Process p in process)
            {
                if (!string.IsNullOrEmpty(p.ProcessName))
                {
                    try
                    {
                       if(p.MainWindowTitle=="")
                            p.Kill();
                    }
                    catch { }
                }
            }
        }
        catch { }
    }

    // You can use the following method to automatically open the PDF after export if you wish
    // Make sure that the file actually exists first...
    if (System.IO.File.Exists(outputPath))
    {
        System.Diagnostics.Process.Start(outputPath);
    }

    return exportSuccessful;
}
```

## Convert excel to pdf

```csharp
public bool ExportWorkbookToPdf(string FileOpen, string outputPath)
{
    // If either required string is null or empty, stop and bail out
    if (string.IsNullOrEmpty(FileOpen) || string.IsNullOrEmpty(outputPath))
    {
        return false;
    }

    // Create COM Objects
    Microsoft.Office.Interop.Excel.Application excelApplication;
    Microsoft.Office.Interop.Excel.Workbook excelWorkbook;

    // Create new instance of Excel
    excelApplication = new Microsoft.Office.Interop.Excel.Application();

    // Make the process invisible to the user
    excelApplication.ScreenUpdating = false;

    // Make the process silent
    excelApplication.DisplayAlerts = false;

    // Open the workbook that you wish to export to PDF
    excelWorkbook = excelApplication.Workbooks.Open(FileOpen);

    // If the workbook failed to open, stop, clean up, and bail out
    if (excelWorkbook == null)
    {
        excelApplication.Quit();

        excelApplication = null;
        excelWorkbook = null;

        return false;
    }

    var exportSuccessful = true;
    try
    {
        // Call Excel's native export function (valid in Office 2007 and Office 2010, AFAIK)
        excelWorkbook.ExportAsFixedFormat(Microsoft.Office.Interop.Excel.XlFixedFormatType.xlTypePDF, outputPath);
    }
    catch (System.Exception ex)
    {
        // Mark the export as failed for the return value...
        exportSuccessful = false;

        // Do something with any exceptions here, if you wish...
        // MessageBox.Show...
    }
    finally
    {
        // Close the workbook, quit the Excel, and clean up regardless of the results...
        excelWorkbook.Close();
        excelApplication.Quit();

        excelApplication = null;
        excelWorkbook = null;
        //ไว้สำหรับไม่ยอมตัด Process backend
        try
        {
            System.Diagnostics.Process[] process = System.Diagnostics.Process.GetProcessesByName("Excel");
            foreach (System.Diagnostics.Process p in process)
            {
                if (!string.IsNullOrEmpty(p.ProcessName))
                {
                    try
                    {
                        if (p.MainWindowTitle == "")
                            p.Kill();
                    }
                    catch { }
                }
            }
        }
        catch { }
    }

    //// You can use the following method to automatically open the PDF after export if you wish
    //// Make sure that the file actually exists first...
    //if (System.IO.File.Exists(outputPath) )
    //{
    //    System.Diagnostics.Process.Start(outputPath);
    //}

    return exportSuccessful;
}

Convert Image to pdf

public bool ExportImagesToPdf(string PathIn, string output)
{
    if (string.IsNullOrEmpty(PathIn) || string.IsNullOrEmpty(output))
    {
        return false;
    }

    //iTextSharp.text.Rectangle pageSize = null;

    //using (var srcImage = new Bitmap(imagepaths[0].ToString()))
    //{
    //    pageSize = new iTextSharp.text.Rectangle(0, 0, srcImage.Width, srcImage.Height);
    //}

    //using (var ms = new MemoryStream())
    //{
    //    var document = new iTextSharp.text.Document(pageSize, 0, 0, 0, 0);
    //    iTextSharp.text.pdf.PdfWriter.GetInstance(document, ms).SetFullCompression();
    //    document.Open();
    //    var image = iTextSharp.text.Image.GetInstance(imagepaths[0].ToString());
    //    document.Add(image);
    //    document.Close();

    //    File.WriteAllBytes(pdfpath + "cheque.pdf", ms.ToArray());
    //}

    try
    {
        //Create a new document
        iTextSharp.text.Document Doc = new iTextSharp.text.Document(PageSize.A4);
        //Store the document on the desktop
        string PDFOutput = output;//Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.Desktop), "Output2.pdf");
        PdfWriter writer = PdfWriter.GetInstance(Doc, new FileStream(PDFOutput, FileMode.Create, FileAccess.Write, FileShare.Read));

        //Open the PDF for writing
        Doc.Open();

        ////give folder from your local system that contains images
        //string Folder = PathIn;
        //foreach (string F in System.IO.Directory.GetFiles(Folder, "*.jpg"))  //ทั้ง folder
        //{
            iTextSharp.text.Image image1 = iTextSharp.text.Image.GetInstance(PathIn);
            ////image1.SetAbsolutePosition(10f, 10f);
            //image1.ScaleAbsolute(400, 400);

        //----------Auto Scale--------------

        float width = 600;
        float height = 800;
        float h = image1.ScaledHeight;
        float w = image1.ScaledWidth;
        if (h > 100) h = h - 20;
        if (w > 100) w = w - 20;

        float scalePercent;
        image1.ScaleAbsolute(w, h);
        // scale percentage is dependent on whether the image is
        // 'portrait' or 'landscape'
        if (h > w)
        {
            // only scale image if it's height is __greater__ than
            // the document's height, accounting for margins
            if (h > height)
            {
                scalePercent = height / h;
                image1.ScaleAbsolute(w * scalePercent, h * scalePercent);
            }
        }
        else
        {
            // same for image width
            if (w > width)
            {
                scalePercent = width / w;
                image1.ScaleAbsolute(w * scalePercent, h * scalePercent);
            }

        }
        //-------------------------

        //Insert a page
        Doc.NewPage();
            //Add image
            Doc.Add(image1);
        //}

        //Close the PDF
        Doc.Close();
    }
    catch (Exception ex) { }
    return true;
}
```
