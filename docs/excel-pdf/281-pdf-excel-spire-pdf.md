---
title: "แปลง PDF เป็น Excel (Spire.PDF)"
category: excel-pdf
tags: ["pdf", "excel", "spire"]
aliases: ["export", "ส่งออก", "เอ็กเซล", "xlsx", "epplus", "พีดีเอฟ"]
languages: ["csharp"]
source_rows: ["3.128"]
---

# แปลง PDF เป็น Excel (Spire.PDF)

แปลง pdf to excel

```csharp
อย่าลืม Nuget spire.pdf

using Spire.Pdf;
using Spire.Pdf.Conversion;

private void ConvertPDFToExcel()
{
    try
    {
        //Initialize an instance of PdfDocument class

        PdfDocument pdf = new PdfDocument();

        //Load the PDF document

        pdf.LoadFromFile("X:\\FILESERVER\\Customer\\FILESERVER\\2103\\21-03-0001.pdf");

        ////Create an object of XlsxLineLayoutOptions class
        ////the five parameters are: bool convertToMultipleSheet, bool rotatedText, bool splitCell, bool wrapText, bool overlapTex
        //XlsxLineLayoutOptions options = new XlsxLineLayoutOptions(true, true, false, true, false);

        ////Set PDF to XLSX convert options
        //pdf.ConvertOptions.SetPdfToXlsxOptions(options);

        pdf.SaveToFile("X:\\FILESERVER\\Customer\\FILESERVER\\2103\\PdfToExcel2.xlsx", FileFormat.XLSX);
    }
    catch (Exception ex) { MessageBox.Show(ex.ToString()); }

}
```
