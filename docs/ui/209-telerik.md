---
title: "ปุ่ม Telerik และใส่รูปในปุ่ม"
category: ui
tags: ["RadButton", "image"]
aliases: ["button", "teltrik", "telelik", "rad"]
languages: ["csharp"]
source_rows: ["3.53"]
---

# ปุ่ม Telerik และใส่รูปในปุ่ม

ปุ่ม

ใส่รูปใน ปุ่ม

```csharp
https://demos.telerik.com/aspnet-ajax/button/examples/embeddedicons/defaultcs.aspx

https://docs.telerik.com/devtools/aspnet-ajax/controls/button/button-types/icons/embedded-icons

protected void Page_Init(object sender, EventArgs e)
{
string[] embeddedIcons = new string[] { "rbAdd", "rbRemove", "rbOk", "rbCancel", "rbUpload", "rbDownload", "rbPrevious", "rbNext", "rbOpen", "rbAttach",
"rbSave", "rbConfig", "rbPrint", "rbRefresh", "rbSearch", "rbHelp", "rbCart", "rbEdit", "rbRSS", "rbMail", "rbFB", "rbTwitter"};

for (int i = 0; i < embeddedIcons.Length; i++)
{
    string currIcon = embeddedIcons[i];
    string currIcon24 = currIcon + "24";

    ConfigureTableIcons16(currIcon, i.ToString());
    ConfigureTableIcons24(currIcon24, i.ToString());
}
}

protected void ConfigureTableIcons16(string icon, string index)
{
//Add class name for 16px icons:
HtmlTableRow row1 = new HtmlTableRow();
AddRowIconClassName(icon, table1, row1);

//Add RadButton 16px color icons, Default skin:
AddRadButtonWithIcon("0" + index, icon, "Default", null, null, table1, row1);

//Add RadButton 16px monochrome white icons, Glow skin:
AddRadButtonWithIcon("1" + index, icon, "Glow", null, 5, table1, row1);

//Add RadButton 16px monochrome black icons, MetroTouch skin:
AddRadButtonWithIcon("2" + index, icon, "MetroTouch", null, null, table1, row1);
}

protected void ConfigureTableIcons24(string icon, string index)
{
//Add class name for 24px icons:
HtmlTableRow row1 = new HtmlTableRow();
AddRowIconClassName(icon, table2, row1);

//Add RadButton 24px color icons, Default skin:
AddRadButtonWithIcon("3" + index, icon, "Default", 65, null, table2, row1);

//Add RadButton 24px monochrome white icons, Glow skin:
AddRadButtonWithIcon("4" + index, icon, "Glow", 65, 20, table2, row1);

//Add RadButton 24px monochrome black icons, MetroTouch skin:
AddRadButtonWithIcon("5" + index, icon, "MetroTouch", 65, 20, table2, row1);
}

protected void AddRowIconClassName(string icon, HtmlTable table, HtmlTableRow row)
{
HtmlTableCell cell1 = new HtmlTableCell();
cell1.InnerHtml = icon;
row.Cells.Add(cell1);
table.Rows.Add(row);
}

protected void AddRadButtonWithIcon(string ID, string IconName, string Skin, int? Height, int? Top, HtmlTable table, HtmlTableRow row)
{
HtmlTableCell cell = new HtmlTableCell();
RadButton RadButton1 = new RadButton()
{
    ID = "RadButton1" + ID,
    Text = IconName,
    Skin = Skin,
};
if (Height != null)
    RadButton1.Height = Unit.Pixel((int)Height);

RadButton1.Icon.PrimaryIconCssClass = IconName;
if (Top != null)
    RadButton1.Icon.PrimaryIconTop = Unit.Pixel((int)Top);

cell.Controls.Add(RadButton1);
row.Cells.Add(cell);
table.Rows.Add(row);
}
```

![ปุ่ม Telerik และใส่รูปในปุ่ม](../../images/209-telerik-1.png)
