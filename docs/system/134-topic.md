---
title: "ดึงรายการโปรแกรมที่ติดตั้งในเครื่อง"
category: system
tags: ["installed software", "registry"]
aliases: []
languages: ["csharp"]
source_rows: ["2.94"]
---

# ดึงรายการโปรแกรมที่ติดตั้งในเครื่อง

```csharp
Value / Windows Installer property

DisplayName ==> ProductName property
DisplayVersion ==> Derived from ProductVersion property
Publisher ==> Manufacturer property
VersionMinor ==> Derived from ProductVersion property
VersionMajor ==> Derived from ProductVersion property
Version ==> Derived from ProductVersion property
HelpLink ==> ARPHELPLINK property
HelpTelephone ==> ARPHELPTELEPHONE property
InstallDate ==> The last time this product received service.
The value of this property is replaced each time a patch is applied or removed from
the product or the /v Command-Line Option is used to repair the product.
If the product has received no repairs or patches this property contains
the time this product was installed on this computer.
InstallLocation ==> ARPINSTALLLOCATION property
InstallSource ==> SourceDir property
URLInfoAbout ==> ARPURLINFOABOUT property
URLUpdateInfo ==> ARPURLUPDATEINFO property
AuthorizedCDFPrefix ==> ARPAUTHORIZEDCDFPREFIX property
Comments ==> Comments provided to the Add or Remove Programs control panel.
Contact ==> Contact provided to the Add or Remove Programs control panel.
EstimatedSize ==> Determined and set by the Windows Installer.
Language ==> ProductLanguage property
ModifyPath ==> Determined and set by the Windows Installer.
Readme ==> Readme provided to the Add or Remove Programs control panel.
UninstallString ==> Determined and set by Windows Installer.
SettingsIdentifier ==> MSIARPSETTINGSIDENTIFIER property

private string Getinstalledsoftware()
{
    string Software = null;
    string InstallLocation = null;
    string Software_Old = "";
    int Count = 0;
    string InstallDate = "";
    string SoftwareKey = @"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall";
    using (RegistryKey rk = Registry.LocalMachine.OpenSubKey(SoftwareKey))
    {
        foreach (string skName in rk.GetSubKeyNames())
        {
            using (RegistryKey sk = rk.OpenSubKey(skName))
            {
                try
                {
                    if (!(sk.GetValue("DisplayName") == null))
                    {
                        Count = 0;
                        if (sk.GetValue("InstallLocation") == null)
                        {

                            Software = sk.GetValue("DisplayName") + "";
                            InstallDate = sk.GetValue("InstallDate") + "";
                           //Datetime = DateTime.ParseExact(InstallDate, "dd/MM/yyyy", new CultureInfo("en-US"));
                            //InstallDate = Convert.ToDateTime(InstallDate).ToString("dd/MM/yyyy");

                            //Software += sk.GetValue("DisplayName") + " - Install path not known\n";
                            foreach (GridViewRowInfo rowInfo in dgvData.Rows)
                            {
                                Software_Old = ClassLibrary.BaseClass.TSt(rowInfo.Cells["Name"].Value);
                                if (Software == Software_Old)
                                {
                                    Count = 1;
                                    break;
                                }
                            }
                            if(Count == 0)
                                dgvData.Rows.Add("", Software, "Install path not known", InstallDate, "");
                        }
                        else
                        {
                            Software = sk.GetValue("DisplayName") + "";
                            InstallLocation = sk.GetValue("InstallLocation")+"";
                            InstallDate = sk.GetValue("InstallDate") + "";
                            //InstallDate = Convert.ToDateTime(InstallDate).ToString("dd/MM/yyyy");
                            //Software += sk.GetValue("DisplayName") + " - " + sk.GetValue("InstallLocation") + "\n";

                            foreach (GridViewRowInfo rowInfo in dgvData.Rows)
                            {
                                Software_Old = ClassLibrary.BaseClass.TSt(rowInfo.Cells["Name"].Value);
                                if (Software == Software_Old)
                                {
                                    Count = 1;
                                    break;
                                }
                            }
                            if (Count == 0)
                                dgvData.Rows.Add("", Software, InstallLocation, InstallDate, "");
                        }
                        //dgvData.Rows.Add("", Software, "", "");
                    }

                }
                catch (Exception ex)
                {
                    MessageBox.Show(ex.Message);
                }
            }
        }
    }
    return Software;
}
```
