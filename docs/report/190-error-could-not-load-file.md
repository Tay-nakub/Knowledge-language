---
title: "แก้ Error: Could not load file or assembly (Crystal Reports)"
category: report
tags: ["crystal reports", "error", "app.config"]
aliases: ["รายงาน", "rpt", "print", "ปริ้น", "พิมพ์", "ไฟล์", "folder", "โฟลเดอร์", "โฟร์เดอร์", "path", "part"]
languages: []
source_rows: ["3.34"]
---

# แก้ Error: Could not load file or assembly (Crystal Reports)

supportedRuntime

ถ้า ERROR แบบนี้ ทำวิธีตามนี้

https://www.aspsnippets.com/Articles/Crystal-Reports-Could-not-load-file-or-assembly-crdbadoplusdll.aspx

https://stackoverflow.com/questions/27440663/exception-with-crystal-reports

<?xml version="1.0"?>
<configuration>
<configSections>
</configSections>
<connectionStrings>
<add name="TTStock.Properties.Settings.DB_CustomerConnectionString2"
    connectionString="Data Source=YOUR_SERVER;Initial Catalog=DB_Customer;User ID=YOUR_USER"
    providerName="System.Data.SqlClient" />
</connectionStrings>

<startup useLegacyV2RuntimeActivationPolicy="true">
<supportedRuntime version="v4.0" sku=".NETFramework,Version=v4.0"/>
</startup>

</configuration>

![แก้ Error: Could not load file or assembly (Crystal Reports)](../../images/190-error-could-not-load-file-1.png)
