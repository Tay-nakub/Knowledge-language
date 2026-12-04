---
title: "ใส่ลายน้ำ (Watermark) ใน PDF"
category: excel-pdf
tags: ["watermark", "pdf"]
aliases: ["พีดีเอฟ"]
languages: ["csharp"]
source_rows: ["3.29"]
---

# ใส่ลายน้ำ (Watermark) ใน PDF

ลายน้ำ

```csharp
     string inputfilepath = @"\\FILESERVER\0-Programmer\Test Full.pdf";
    string outputfilepath =;// @"\\FILESERVER\0-Programmer\Temp2.pdf";
                                 //string ModelPicName = @"\\FILESERVER\0-Programmer\7194238_preview.png";

#region watermark Image
                                 //bool re = AddWatermark(inputfilepath, outputfilepath, ModelPicName);
                                 //if (re)
                                 //{
                                 //    System.Diagnostics.Process.Start(outputfilepath);
                                 //}
                                 #endregion

                                 #region watermarkText Text

                                 string[] watermarkText = new String[2];
                                 watermarkText[0] = DrawingID;
                                 watermarkText[1] = "ttfuji tool support co.,ltd";
                                 //watermarkText[2] = "ttfuji tool support co.,ltd";
                                 //watermarkText[3] = "ttfuji tool support co.,ltd";
                                 //watermarkText[4] = "ttfuji tool support co.,ltd";
                                 float watermarkRotation = 45f;
                                 float watermarkFontOpacity = 0.3f;//0.3f
                                 iTextSharp.text.BaseColor watermarkFontColor = iTextSharp.text.BaseColor.GRAY;
                                 float watermarkFontSize = 48;
                                 iTextSharp.text.pdf.BaseFont watermarkFont = null;

                                 bool re_ = AddWatermarkText(inputfilepath, outputfilepath, watermarkText, watermarkFont, watermarkFontSize, watermarkFontColor, watermarkFontOpacity, watermarkRotation);
                                 if (re_)
                                 {
                                     //System.Diagnostics.Process.Start(outputfilepath);
                                     //if (File.Exists(inputfilepath)) //เช็คว่ามีไฟล์ไหม
                                     {
                                         File.Delete(inputfilepath);
                                     }

                                     ck_copydrawing = true;
                                 }
                                 #endregion

     public static bool AddWatermark(string inputfilepath, string outputfilepath, string ModelPicName)
     {
         iTextSharp.text.pdf.PdfReader pdfReader = null;
         iTextSharp.text.pdf.PdfStamper pdfStamper = null;
         try
         {
             pdfReader = new iTextSharp.text.pdf.PdfReader(inputfilepath);
             int numberOfPages = pdfReader.NumberOfPages;
             iTextSharp.text.Rectangle pagesize = pdfReader.GetPageSize(1);
             pdfStamper = new iTextSharp.text.pdf.PdfStamper(pdfReader, new FileStream(outputfilepath, FileMode.Create));
             iTextSharp.text.pdf.PdfContentByte waterMarkContent;

             iTextSharp.text.Image image = iTextSharp.text.Image.GetInstance(ModelPicName);
             image.GrayFill = 20;//Transparency, gray fill
             //float waterLeft = pagesize.Width - image.Width - left;
             //float waterTop = pagesize.Height - image.Height - top;
             //image.SetAbsolutePosition(waterLeft, waterTop);

             image.Alignment = iTextSharp.text.Image.ALIGN_MIDDLE;
             image.ScaleToFit(pagesize.Width, pagesize.Height);
             image.Alignment = iTextSharp.text.Image.UNDERLYING;
             //image.SetAbsolutePosition((pagesize.Width - image.ScaledWidth) / 2, (pagesize.Height - image.ScaledHeight) / 10);
             image.SetAbsolutePosition((pagesize.Width) / 100, 0);

             for (int i = 1; i <= numberOfPages; i++)
             {
                 waterMarkContent = pdfStamper.GetOverContent(i);//.GetUnderContent(i);
                 waterMarkContent.AddImage(image);

             }
             return true;
         }
         catch (Exception ex)
         {
             ex.Message.Trim();
             return false;
         }
         finally
         {
             if (pdfStamper != null)
                 pdfStamper.Close();

             if (pdfReader != null)
                 pdfReader.Close();
         }
     }

     public static bool AddWatermarkText(string sourceFile, string outputFile, string[] watermarkText
         , iTextSharp.text.pdf.BaseFont watermarkFont = null
         , float watermarkFontSize = 48
         , iTextSharp.text.BaseColor watermarkFontColor = null
         , float watermarkFontOpacity = 0.3f
         , float watermarkRotation = 45f)
     {
         bool re = false;

         iTextSharp.text.pdf.PdfReader reader = null;
         iTextSharp.text.pdf.PdfStamper stamper = null;
         iTextSharp.text.pdf.PdfGState gstate = null;
         iTextSharp.text.pdf.PdfContentByte underContent = null;
         iTextSharp.text.Rectangle rect = null;
         float currentY = 0f;
         float offset = 0f;
         int pageCount = 0;
         try
         {
             reader = new iTextSharp.text.pdf.PdfReader(sourceFile);
             rect = reader.GetPageSizeWithRotation(1);
             stamper = new iTextSharp.text.pdf.PdfStamper(reader, new System.IO.FileStream(outputFile, System.IO.FileMode.Create));
             if (watermarkFont == null)
             {
                 watermarkFont = iTextSharp.text.pdf.BaseFont.CreateFont(iTextSharp.text.pdf.BaseFont.HELVETICA, iTextSharp.text.pdf.BaseFont.CP1252, iTextSharp.text.pdf.BaseFont.NOT_EMBEDDED);
             }
             if (watermarkFontColor == null)
             {
                 watermarkFontColor = iTextSharp.text.BaseColor.BLUE;
             }
             gstate = new iTextSharp.text.pdf.PdfGState();
             gstate.FillOpacity = watermarkFontOpacity;
             gstate.StrokeOpacity = watermarkFontOpacity;
             pageCount = reader.NumberOfPages;// .NumberOfPages();
             for (int i = 1; i <= pageCount; i++)
             {
                 underContent = stamper.GetOverContent(i);
                 var _with1 = underContent;
                 _with1.SaveState();
                 _with1.SetGState(gstate);
                 _with1.SetColorFill(watermarkFontColor);
                 _with1.BeginText();
                 _with1.SetFontAndSize(watermarkFont, watermarkFontSize);
                 _with1.SetTextMatrix(30, 30);
                 if (watermarkText.Length > 1)
                 {
                     currentY = (rect.Height / 2) + ((watermarkFontSize * watermarkText.Length) / 2);
                 }
                 else
                 {
                     currentY = (rect.Height / 2);
                 }
                 for (int j = 0; j <= watermarkText.Length - 1; j++)
                 {
                     if (watermarkText.Length == 2)
                     {
                         if (j == 0)
                         {
                             float currentY_temp = (rect.Height / 4);

                             _with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_CENTER, watermarkText[j], rect.Width / 2, currentY_temp, watermarkRotation);
                         }
                         else
                         {
                             float currentY_temp = (rect.Height / 4);
                             _with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_CENTER, watermarkText[j], rect.Width / 2, currentY_temp * 3, watermarkRotation);
                         }

                     }
                     else
                     {
                         if (j > 0)
                         {
                             offset = (j * watermarkFontSize) + (watermarkFontSize / 1) * j;
                         }
                         else
                         {
                             offset = 0f;
                         }
                         _with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_CENTER, watermarkText[j], rect.Width / 2, currentY - offset, watermarkRotation);

if (Fixlocation == "Fix")
                    {
                        _with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_LEFT, watermarkText[j], 10.0f, 10.0f, watermarkRotation);//ซ้ายล่าง
                        _with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_RIGHT, watermarkText[j], rect.Width - 20, rect.Height - 20, watermarkRotation);//บนขวา
                        //_with1.ShowTextAligned(iTextSharp.text.Element.HEADER, "TTFUJI TT", 10.0f, currentY - offset, watermarkRotation); //กลางซ้าย
                        //_with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_RIGHT, "TERBMAK", rect.Width-20, currentY-20, watermarkRotation);//กลางขวา
                        //_with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_LEFT, "Tay", 10.0f, rect.Height - 20, watermarkRotation);//บนซ้าย
                        //_with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_TOP, "1111", 5.0f, rect.Height - 20, watermarkRotation);//บนซ้าย
                    }
                    else _with1.ShowTextAligned(iTextSharp.text.Element.ALIGN_CENTER, watermarkText[j], rect.Width / 2, currentY - offset, watermarkRotation);

                }

            }
            _with1.EndText();
            _with1.RestoreState();
        }
        stamper.Close();
        reader.Close();
        re = true;
    }
    catch (Exception ex)
    {
        re = false;
        throw ex;
    }
    return re;
}
```
