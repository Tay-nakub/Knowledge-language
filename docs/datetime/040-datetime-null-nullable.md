---
title: "DateTime ที่เป็น null (Nullable / ตรวจค่าว่าง)"
category: datetime
tags: ["null", "Nullable", "DateTime?"]
aliases: ["วันที่", "วันเดือนปี", "เวลา", "timespan", "empty", "isnull"]
languages: ["csharp"]
source_rows: ["1.1", "1.2", "2.0", "2.107"]
---

# DateTime ที่เป็น null (Nullable / ตรวจค่าว่าง)

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## เซตค่าเริ่มต้น Datetime เป็นnull

```csharp
//DTDateTime.NullableValue = null; //ให้ค่าเริ่มต้อ datetime เป็น null
```

```csharp
DT = DateTime.ParseExact(string value, "dd/MM/yyyy", new CultureInfo("en-US"));

การใช้ใส่ค่าเริ่มต้น เดือน M
ddlMM.Text = (DateTime.Today.ToString("(M)",
                CultureInfo.CreateSpecificCulture("en-US")));

lbSupportDate.Text = Convert.ToDateTime(string DT).ToString("dd/MM/yyyy");
```

## จะเก็บค่าเป็น null ได้ เมื่อส่งค่าเข้า database หรือหากต้องการส่ง datatime ก็ได้

```csharp
DateTime? DD = null;

,
DateTime DD = DateTime.Now;
```

## เช็ค Datetime เป็นค่า null หรือ ว่าง หรือไม่

```csharp
DateTime DateNow = DateTime.Now;
if (DateTime.TryParse(DTCompletedDate.Value.ToString("dd/MM/yyyy"), out DateNow))
{
    DTCompletedDate.Value = DateTime.Now;
}
```
