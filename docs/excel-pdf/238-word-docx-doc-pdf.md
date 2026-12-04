---
title: "แปลง Word (Docx/Doc) เป็น PDF"
category: excel-pdf
tags: ["word", "pdf", "convert"]
aliases: ["พีดีเอฟ"]
languages: ["csharp"]
source_rows: ["3.83"]
---

# แปลง Word (Docx/Doc) เป็น PDF

```csharp
public bool ExportDocxToPdf(string PathIn,string Output)
{
    this.Cursor = Cursors.WaitCursor;

    if (string.IsNullOrEmpty(PathIn) || string.IsNullOrEmpty(Output))
    {
        return false;
    }

    try
    {
        object misValue = System.Reflection.Missing.Value;
        String PATH_APP_PDF = Output;

        var WORD = new Microsoft.Office.Interop.Word.Application();

        Microsoft.Office.Interop.Word.Document doc = WORD.Documents.Open(PathIn);
        doc.Activate();

        doc.SaveAs2(@PATH_APP_PDF, Microsoft.Office.Interop.Word.WdSaveFormat.wdFormatPDF, misValue, misValue, misValue,
        misValue, misValue, misValue, misValue, misValue, misValue, misValue);

        doc.Close();
        WORD.Quit();

        releaseObject(doc);
        releaseObject(WORD);
    }catch(Exception ex) { MessageBox.Show(ex.Message); return false; }
    finally { this.Cursor = Cursors.Default; }
    return true;
}
```
