---
title: "เลือกโฟลเดอร์ด้วย FolderBrowserDialog"
category: file
tags: ["FolderBrowserDialog", "folder"]
aliases: ["file", "ไฟล์", "โฟร์เดอร์", "path", "part"]
languages: ["csharp"]
source_rows: ["0.41"]
---

# เลือกโฟลเดอร์ด้วย FolderBrowserDialog

```csharp
this.folderBrowserDialog1.ShowNewFolderButton = false;

this.folderBrowserDialog1.RootFolder =
     System.Environment.SpecialFolder.MyComputer;

DialogResult result = this.folderBrowserDialog1.ShowDialog();
if (result == DialogResult.OK)
{
    // the code here will be executed if the user presses Open in
    // the dialog.

    string foldername = this.folderBrowserDialog1.SelectedPath;
    //foreach (string f in   Directory.GetFiles(foldername))
    //this.listBox1.Items.Add(f);
    txtbrowserfolder.Text = foldername;
}
```
