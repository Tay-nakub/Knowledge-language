---
title: "เรียก DataClass โดยอ่านค่าจาก Web.config / Settings"
category: connection
tags: ["web.config", "settings", "DataContext"]
aliases: []
languages: ["csharp"]
source_rows: ["3.129"]
---

# เรียก DataClass โดยอ่านค่าจาก Web.config / Settings

โดย Get การตั้งค่าที่ WebConfig.

```csharp
สร้าง Setting.settings ที่อยู่ใน Properties เพื่อกำหนดค่า database
ระบบจะสร้าง Config ที่ Webconfig ให้ copy name มาใส่แทน YourConnectionString
เขียนตัว connect using

using (var db = new DataClasses1DataContext(ConfigurationManager.ConnectionStrings["YourConnectionString"].ConnectionString)) {
// Code to interact with your database var customers = db.Customers.ToList(); foreach (var customer in customers) { Console.WriteLine(customer.Name);
}
}
```
