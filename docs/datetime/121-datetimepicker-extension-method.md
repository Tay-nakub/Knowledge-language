---
title: "DateTimePicker และ Extension Method"
category: datetime
tags: ["DateTimePicker", "extension method"]
aliases: []
languages: ["csharp"]
source_rows: ["2.81"]
---

# DateTimePicker และ Extension Method

Picker

```csharp
                                                                namespace ExtensionMethods
    using System.Globalization;
    public static class DateTimeExtensions
    {
        public static DateTime ToDateTime(
            this string strFdate,
            string format = "ddMMyyyy")
        {
            var r = DateTime.ParseExact(
                strFdate,
                format,
                CultureInfo.InvariantCulture);
            return r;
        }
    }
}
var date = DateTime.ParseExact(Temp_Eff, "yyyyMMdd", CultureInfo.InvariantCulture);
var date = DateTime.ParseExact(“20150831”, "yyyyMMdd", CultureInfo.InvariantCulture);

this.radDateTimePicker1.Culture = new System.Globalization.CultureInfo("en-US");

CultureInfo info = new CultureInfo("th-TH");
this.radDateTimePicker1.Culture = info;
```
