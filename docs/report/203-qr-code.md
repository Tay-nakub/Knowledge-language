---
title: "สร้าง QR Code"
category: report
tags: ["qrcode", "barcode"]
aliases: []
languages: ["csharp"]
source_rows: ["3.47"]
---

# สร้าง QR Code

```csharp
byte[] barcode = ReportClass.SaveQRCode2D(kbid);

private static byte[] ImageToByteArray(System.Drawing.Image imageIn)
{
    try
    {
        using (MemoryStream ms = new MemoryStream())
        {
            imageIn.Save(ms, System.Drawing.Imaging.ImageFormat.Png);
            return ms.ToArray();
        }
    }
    catch (Exception ex) { return null; }
}
//Barcode 2D
public static byte[] SaveQRCode2D(string Condition)
{
    try
    {
        //string Data2D = "ReqNo-";
        ////-----------ทำ บาร์โค้ด 2D
        //if (Condition.Equals("Kanban"))
        //    Data2D = "";

        //Data2D = txtReqNo.Text;
        //// สร้าง Image 2D
        Image image2D = QRBarcode2D(Condition);
        //// แปลง Image เป็น Byte เพิ่อนำเข้า SQL
        //bye_2D = ImageToByteArray(image2D);
        //-----------------------

        return ImageToByteArray(image2D);
    }
    catch (Exception ex) { return null; }
}
private static Image QRBarcode2D(string SystemNo)
{
    // System.Threading.Thread.Sleep(5000);
    QRCodeEncoder qrCodeEncoder = new QRCodeEncoder();
    try
    {
        //SystemNo = SystemNo.Substring(0, 35);
        String encoding = "Byte";
        if (encoding == "Byte")
        {
            qrCodeEncoder.QRCodeEncodeMode = QRCodeEncoder.ENCODE_MODE.BYTE;
        }
        else if (encoding == "AlphaNumeric")
        {
            qrCodeEncoder.QRCodeEncodeMode = QRCodeEncoder.ENCODE_MODE.ALPHA_NUMERIC;
        }
        else if (encoding == "Numeric")
        {
            qrCodeEncoder.QRCodeEncodeMode = QRCodeEncoder.ENCODE_MODE.NUMERIC;
        }

        try
        {
            int scale = Convert.ToInt32(3);
            qrCodeEncoder.QRCodeScale = scale;
        }
        catch
        {
            //MessageBox.Show("Invalid size!" + ex.Message);
            // return;
        }

        try
        {
            int version = 3;
            qrCodeEncoder.QRCodeVersion = version;
        }
        catch
        {
            // MessageBox.Show("Invalid version !" + ex.Message);
        }

        string errorCorrect = "M";
        if (errorCorrect == "L")
            qrCodeEncoder.QRCodeErrorCorrect = QRCodeEncoder.ERROR_CORRECTION.L;
        else if (errorCorrect == "M")
            qrCodeEncoder.QRCodeErrorCorrect = QRCodeEncoder.ERROR_CORRECTION.M;
        else if (errorCorrect == "Q")
            qrCodeEncoder.QRCodeErrorCorrect = QRCodeEncoder.ERROR_CORRECTION.Q;
        else if (errorCorrect == "H")
            qrCodeEncoder.QRCodeErrorCorrect = QRCodeEncoder.ERROR_CORRECTION.H;

    }
    catch (Exception ex) { }//ErrorAdd("INV EXEx", ex.ToString(), "BaseClass TAXWin.cs"); }
    String data = SystemNo;
    return qrCodeEncoder.Encode(data);
}
```
