---
title: "เลือกไฟล์และจำกัดขนาดไฟล์ (OpenFileDialog)"
category: file
tags: ["OpenFileDialog", "file size", "bytes"]
aliases: ["folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["2.71"]
---

# เลือกไฟล์และจำกัดขนาดไฟล์ (OpenFileDialog)

เลือกรูปหรือไฟล์งาน

หานามสกุล ของ PartFile

```csharp
ขอมูลจะถูกเก็บเป็น bytes
1073741824 = 1 GB

try
{
    OpenFileDialog openFileDialog1 = new OpenFileDialog();

    openFileDialog1.AddExtension = true;
    openFileDialog1.FileName = "";
    openFileDialog1.Filter = "Pdf Files|*.pdf";
    if (openFileDialog1.ShowDialog() == DialogResult.OK)
    {

        radBrowseEditor1.Value = openFileDialog1.FileName;
        //    System.IO.FileInfo sizex = new System.IO.FileInfo(openFileDialog1.FileName);
        //    if (!(sizex.Length > 1024857))
        //    {
        //        txtIMG.Text = openFileDialog1.FileName;
        //    }
        //    else { MessageBox.Show("Size Limit 1 Mb"); }
    }
}
catch (Exception ex) { MessageBox.Show(ex.Message); }
-----------------------------------------------------

try
{
            OpenFileDialog openFileDialog1 = new OpenFileDialog();

    openFileDialog1.AddExtension = true;
    openFileDialog1.FileName = "";
    openFileDialog1.Filter = "AllPicture  JPEG (*.JPG,*.JPEG)|*.JPG|PNG (*.PNG)|*.PNG|GIF (*.GIF)|*.GIF|TIFF (*.TIF,*.TIFF)|*.TIF";
    if (openFileDialog1.ShowDialog() == DialogResult.OK)
    {
        System.IO.FileInfo sizex = new System.IO.FileInfo(openFileDialog1.FileName);
        if (!(sizex.Length > 1024857))
        {
            txtIMG.Text = openFileDialog1.FileName;
        }
        else { MessageBox.Show("Size Limit 1 Mb"); }
    }
}
catch (Exception ex) { BaseClass.ErrorAdd("Borwse", ex.ToString(), this.Name); }

if (Convert.ToString(Path.GetExtension(openFileDialog1.FileName)).ToUpper().Equals(".SQL")
|| Convert.ToString(Path.GetExtension(openFileDialog1.FileName)).ToUpper().Equals(".TXT")
)

เช็คว่าใน Path มี Folder ซ่อนหรือไม่ ถ้ามีก็จะวนแล้วส่ง Folder ไปเช็คขนาดไฟล์
long b = 0;
string[] F = Directory.GetDirectories(p);
long directorySize = 0;
foreach (string Name_F in F)
{
     directorySize += GetDirectorySize(Name_F);//หาขนาดของ ไฟล์ทั้งหมดแต่ไม่ได้วนหาใน Folder

}
b = directorySize;

return b;

การเช็คขนาดของFolder (ไฟล์) แต่ไม่ได้เช็คใน Folder ถ้ามีFolderซ่อน
static long GetDirectorySize(string p)
{
    // 1.
    // Get array of all file names.
    string[] a = Directory.GetFiles(p, "*.*");

    // 2.
    // Calculate total bytes of all files in a loop.
    long b = 0;
    foreach (string name in a)
    {
        // 3.
        // Use FileInfo to get length of each file.
        FileInfo info = new FileInfo(name);
        b += info.Length;
    }
    // 4.
    // Return total size
    return b;
}

การใช้ FolderBrowserDialog หรือเปิดไฟล์แบบFolder โดยมีการตรวจสอบขนาดไฟล์

try
{
    this.folderBrowserDialog1.ShowNewFolderButton = false;
    this.folderBrowserDialog1.RootFolder =
         System.Environment.SpecialFolder.MyComputer;
    DialogResult result = this.folderBrowserDialog1.ShowDialog();
    if (result == DialogResult.OK)
    {
        //System.IO.FileInfo sizex = new System.IO.FileInfo(openFileDialog1.FileName);
        //if (!(sizex.Length > 1024857))

        System.IO.FileInfo sizex = new System.IO.FileInfo(folderBrowserDialog1.SelectedPath);
        string foldername = this.folderBrowserDialog1.SelectedPath;
        // Path specified.
        foldername = folderBrowserDialog1.SelectedPath;
        // Calculate total size of all pngs.
        long directorySize = GetDirectorySize(foldername);

        if (!(directorySize > 1048576)) //1048576 = 1 MB  , 1073741824 = 1 GB
        {
            txtbrowserfolder.Text = foldername;
        }
    }
}
catch (Exception ex) { MessageBox.Show(ex.Message); }

การใช้ recursive วน หาขนาดของ Folder

private double GetDirectorySize_temp(string directory)
{
    foreach (string dir in Directory.GetDirectories(directory))
    {
        GetDirectorySize_temp(dir);
    }

    foreach (FileInfo file in new DirectoryInfo(directory).GetFiles())
    {
        size += file.Length;
    }

    return size;
}

การCopy ข้อมูลจากที่หนึ่งไปอีกที่หนึ่ง
string BrowserFolder = txtbrowserfolder.Text;
string sourcePath = BrowserFolder;
string targetPath = @"\\FILESERVER\FMS\ITServiceReq\CopyData\BrowserFoder\";
targetPath += txtReqNo.Text;

CopyFolder(sourcePath, targetPath);

sourceFolder คือ Pathต้นทางที่จะย้าย
destFolder คือ Path ปลายทางที่จะย้าย

public static void CopyFolder(string sourceFolder, string destFolder)
      {
          if (!Directory.Exists(destFolder))
              Directory.CreateDirectory(destFolder);

          string[] files = Directory.GetFiles(sourceFolder);
          foreach (string file in files)
          {
              string name = Path.GetFileName(file);
              string dest = Path.Combine(destFolder, name);
              File.Copy(file, dest,true);
          }
          string[] folders = Directory.GetDirectories(sourceFolder);
          foreach (string folder in folders)
          {
              string name = Path.GetFileName(folder);
              string dest = Path.Combine(destFolder, name);
              CopyFolder(folder, dest);
          }
      }
```
