---
title: "Popup แจ้งเตือนตอนล็อกอิน (NotifyIcon)"
category: ui
tags: ["NotifyIcon", "notification"]
aliases: ["messagebox", "message", "ข้อความแจ้งเตือน", "password", "รหัสผ่าน", "login"]
languages: ["csharp"]
source_rows: ["3.132"]
---

# Popup แจ้งเตือนตอนล็อกอิน (NotifyIcon)

```csharp
#region  NotifyIcon
try
{
    //For .Net 6+ ไม่สามารถใช้กับโปรเจคที่เป็น  .NET Framework 4.0 ได้
    if (Environment.OSVersion.Version.Major >= 10)
    {
        new ToastContentBuilder()
            .AddText("SJC Stock Control")
            .AddText("TAG001 ใกล้หมด")
            .Show();
    }
    else
    {
        //.NET Framework 4.0
        NotifyIcon notify = new NotifyIcon();
        notify.Icon = SystemIcons.Information;
        notify.Visible = true;
        notify.ShowBalloonTip(
            3000,
            "SJC Stock Control",
            "TAG001 ใกล้หมด",
            ToolTipIcon.Info);
    }
}
catch
{
    //MessageBox.Show("TAG001 ใกล้หมด");
}
#endregion
```
