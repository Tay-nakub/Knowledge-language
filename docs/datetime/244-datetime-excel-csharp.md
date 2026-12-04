---
title: "อ่านค่า DateTime จาก Excel เข้า C#"
category: datetime
tags: ["excel", "FromOADate"]
aliases: ["วันที่", "วันเดือนปี", "เวลา", "timespan", "export", "ส่งออก", "เอ็กเซล", "xlsx", "epplus"]
languages: ["csharp"]
source_rows: ["3.90"]
---

# อ่านค่า DateTime จาก Excel เข้า C#

get ค่า datetime จาก Excel เข้า c#

```csharp
  string sDate = (xlRange.Cells[i, 9] as Excel.Range).Value2.ToString();
double date = double.Parse(sDate);
var dateTime = DateTime.FromOADate(date).ToString("yyyyMMdd");

หรือ ใช้ Function
private static DateTime FromExcelSerialDate(int SerialDate)
{
    if (SerialDate > 59) SerialDate -= 1; //Excel/Lotus 2/29/1900 bug
    return new DateTime(1899, 12, 31).AddDays(SerialDate);
}
```
