---
title: "เปิดไฟล์ผ่าน Stream"
category: file
tags: ["stream", "FileStream"]
aliases: ["file", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["3.27"]
---

# เปิดไฟล์ผ่าน Stream

```csharp
private void Print_Drawing_Open(string FileOpen)
{
    try
    {
        if (!FileOpen.Equals(""))
        {
            this.radPdfViewer2.PrintOrientation = PrintOrientation.Landscape;
            //this.radPdfViewer2.LoadDocument(FileOpen);
            using (FileStream fStream = System.IO.File.OpenRead(FileOpen))
            {
                MemoryStream mStream = new MemoryStream();
                mStream.SetLength(fStream.Length);

                fStream.Read(mStream.GetBuffer(), 0, (int)fStream.Length);

                //this.radPdfViewer1.PrintOrientation = PrintOrientation.Landscape;
                this.radPdfViewer2.LoadDocument(mStream);

                fStream.Close();
            }

            try
            {
                this.radPdfViewerNavigator2.CommandBarElement.Rows[0].Strips[0].ItemsLayout.Children[0].Visibility = Telerik.WinControls.ElementVisibility.Hidden;
                this.radPdfViewerNavigator2.CommandBarElement.Rows[0].Strips[0].ItemsLayout.Children[1].Visibility = Telerik.WinControls.ElementVisibility.Hidden;
            }
            catch { }

            radPrintDocument2.Watermark.Text = "UNCONTROL COPY";
            radPrintDocument2.Watermark.TextHOffset = 300;
            radPrintDocument2.Watermark.TextVOffset = 30;
            radPrintDocument2.Watermark.TextAngle = 0;
            radPrintDocument2.Watermark.Font = new Font("Segoe UI", 18);
            radPrintDocument2.Watermark.ForeColor = Color.LightCoral;
            radPrintDocument2.Landscape = true;

            //radPrintDocument1.DefaultPageSettings.PrinterSettings.DefaultPageSettings.Landscape = true;
            try
            {
                RadPrintPreviewDialog dialog2 = new RadPrintPreviewDialog();
                dialog2.Document = radPrintDocument2;
                dialog2.WindowState = FormWindowState.Maximized;
                dialog2.ShowDialog();
            }
            catch { }
        }
        else
            MessageBox.Show("ไม่มีรูป Drawing");
    }
    catch (Exception ex) { MessageBox.Show(ex.Message); }
}
```
