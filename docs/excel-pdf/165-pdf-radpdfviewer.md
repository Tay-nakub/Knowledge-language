---
title: "เปิด PDF ในโปรแกรมด้วย RadPdfViewer"
category: excel-pdf
tags: ["RadPdfViewer", "pdf", "telerik"]
aliases: ["พีดีเอฟ", "teltrik", "telelik"]
languages: ["csharp"]
source_rows: ["3.7"]
---

# เปิด PDF ในโปรแกรมด้วย RadPdfViewer

radPdfViewer
radPdfViewerNavigator

http://www.telerik.com/blogs/get-the-most-out-of-telerik's-pdf-viewer-for-winforms

```csharp
//จะเปิดไฟล์ที่ส่ง Part มาเรย
this.radPdfViewer1.LoadDocument(FileTemp);
using (FileStream fStream = System.IO.File.OpenRead(FileTemp))
{
    MemoryStream mStream = new MemoryStream();
    mStream.SetLength(fStream.Length);
    fStream.Read(mStream.GetBuffer(), 0, (int)fStream.Length);

    this.radPdfViewer1.LoadDocument(mStream);
}
//this.radPdfViewer1.ReadingMode = ReadingMode.OnDemand;
//-----------------------------------------------
// การปิด การเปิด PDF จากที่ อื่น
this.radPdfViewerNavigator1.CommandBarElement.Rows[0].Strips[0].ItemsLayout.Children[0].Visibility = Telerik.WinControls.ElementVisibility.Collapsed;
//---------------
```

![เปิด PDF ในโปรแกรมด้วย RadPdfViewer](../../images/165-pdf-radpdfviewer-1.png)
