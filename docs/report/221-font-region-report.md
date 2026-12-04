---
title: "แก้ Font / Region ญี่ปุ่นให้พิมพ์ Report ได้"
category: report
tags: ["region", "culture", "font"]
aliases: ["รายงาน", "crystal", "rpt", "print", "ปริ้น"]
languages: ["csharp"]
source_rows: ["3.65"]
---

# แก้ Font / Region ญี่ปุ่นให้พิมพ์ Report ได้

Region Japan
ให้สามารถปริ้น Report ได้

RegionInfo.CurrentRegion Property

CurrentUICulture

```csharp
string LocaleName;
int iCountry;
string sCountry;
string Locale;
string iCurrency;
string sCurrency;
string sYearMonth;
string sLongDate;
string sLanguage;
string s1159;
string s2359;
private void KeepRegion()
{
    RegistryKey rkey = Registry.CurrentUser.OpenSubKey(@"Control Panel\International", true);

    ///Set Values

    LocaleName = rkey.GetValue("LocaleName").ToString();
    iCountry = Convert.ToInt16(rkey.GetValue("iCountry"));
    sCountry = rkey.GetValue("sCountry").ToString();
    Locale = rkey.GetValue("Locale").ToString();
    iCurrency = rkey.GetValue("iCurrency").ToString();
    sCurrency = rkey.GetValue("sCurrency").ToString();
    sYearMonth = rkey.GetValue("sYearMonth").ToString();
    sLongDate = rkey.GetValue("sLongDate").ToString();
    sLanguage = rkey.GetValue("sLanguage").ToString();
    s1159 = rkey.GetValue("s1159").ToString();
    s2359 = rkey.GetValue("s2359").ToString();

    rkey.Close();
}
private void RestoreRegion()
{
    RegistryKey rkey = Registry.CurrentUser.OpenSubKey(@"Control Panel\International", true);

    ///Set Values

    rkey.SetValue("LocaleName", LocaleName);
    rkey.SetValue("iCountry", iCountry);
    rkey.SetValue("sCountry", sCountry);
    rkey.SetValue("Locale", Locale);
    rkey.SetValue("iCurrency", iCurrency);
    rkey.SetValue("sCurrency", sCurrency);
    rkey.SetValue("sYearMonth", sYearMonth);
    rkey.SetValue("sLongDate", sLongDate);
    rkey.SetValue("sLanguage", sLanguage);
    rkey.SetValue("s1159", s1159);
    rkey.SetValue("s2359", s2359);

    rkey.Close();
}
private void SetRegionEN()
{
    RegistryKey rkey = Registry.CurrentUser.OpenSubKey(@"Control Panel\International", true);

    ///Set Values

    rkey.SetValue("LocaleName", "en-US");
    rkey.SetValue("iCountry", 1);
    rkey.SetValue("sCountry", "United States");
    rkey.SetValue("Locale", "00000409");
    rkey.SetValue("iCurrency", 0);
    rkey.SetValue("sCurrency", "$");
    rkey.SetValue("sYearMonth", "MMMM yyyy");
    rkey.SetValue("sLongDate", "dddd, MMMM d, yyyy");
    rkey.SetValue("sLanguage", "ENU");
    rkey.SetValue("s1159", "AM");
    rkey.SetValue("s2359", "PM");

    rkey.Close();
}

-ว่างคำสั่งคั่นก่อนเรียก Report
// string CurrentRegion = RegionInfo.CurrentRegion.DisplayName;
               String Region = System.Globalization.RegionInfo.CurrentRegion.DisplayName;
               String Region_Name = System.Globalization.RegionInfo.CurrentRegion.Name;
               // String Language = System.Globalization.CultureInfo.CurrentUICulture.EnglishName;

               if (Region == "Japan" || Region_Name =="JP")
               {
                   KeepRegion();
                   SetRegionEN();
               }
เรียก Report
----------------------*--------------------------------------------------------------*-----------------------------------------------------------*---------------------------------------------------------
//Thread.CurrentThread.CurrentCulture = new CultureInfo("en-US");
CRRReport.rptSourceX.Load(DATA, OpenReportMethod.OpenReportByDefault);
SetDataSourceConnection(CRRReport.rptSourceX);
SetParameter(CRRReport.rptSourceX);
crystalReportViewer1.ReportSource = CRRReport.rptSourceX;
crystalReportViewer1.Zoom(100);

-----------------------*--------------------------------------------------------------*-----------------------------------------------------------*---------------------------------------------------------

ว่างคำสั่งหลังเรียก Report เสร็จ
if (Region == "Japan" || Region_Name == "JP")
{
    RestoreRegion();
}
```
