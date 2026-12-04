---
title: "เปรียบเทียบวันที่ใน C#"
category: datetime
tags: ["compare", "DateTime"]
aliases: ["date", "วันเดือนปี", "เวลา", "time", "timespan"]
languages: ["csharp"]
source_rows: ["2.26"]
---

# เปรียบเทียบวันที่ใน C#

```csharp
//MessageBox.Show("การเช็คว่าเมื่อมีการกรอกวันที่ ย้อนหลังต้องไม่ได้");
//DateTime DT = DateTime.Now;
//DT = DTDatetime.Value;
//MessageBox.Show(Convert.ToString(DT));
DateTime date1 = DTDatetime.Value;
DateTime date2 = DateTime.Now;
int result = DateTime.Compare(date1, date2);
string relationship;

if (result < 0)
{
    relationship = "is earlier than";
    DTDatetime.Value = DateTime.Today;
    MessageBox.Show(date1.ToString() + " " + relationship + " " + date2.ToString());
}
//else if (result == 0)
//    relationship = "is the same time as";
//else
//    relationship = "is later than";
```
