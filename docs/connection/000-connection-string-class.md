---
title: "Connection String ควรเขียนไว้ใน Class กลาง"
category: connection
tags: ["connection", "BaseClass", "xml setting"]
aliases: ["เชื่อมต่อ"]
languages: ["csharp"]
source_rows: ["0.2"]
---

# Connection String ควรเขียนไว้ใน Class กลาง

การ Connection โดย เรียกใช้ setting จาก FMS

```csharp
public static string GetConnection()//การ Connection
{  string Conn = "";            //MasterConnection.MasterConnection.GetConnection(@"D:\IT_Asset\IT_Asset\IT_Asset\bin\Debug\AssetSetting.xml");//การconnection แบบหนึ่งโดย copy Path มาใส่แบบตรงๆ
     Conn = MasterConnection.MasterConnection.GetConnection(System.AppDomain.CurrentDomain.BaseDirectory + "AssetSetting.xml"); // แบบที่สอง นิยมใช้
           return Conn;
}

//------------------------------------------------------------------------
public static string DBconnect { get; set; }
public static string Provider { get; set; }    // DBMS << SQL Server>>
public static string ServerName { get; set; }   // Server
public static string DBLogin { get; set; }      // LoginDb
public static string DBPass { get; set; }       // LoginPass
public static string Security { get; set; }     // True or False
public static string DBName { get; set; }       // db
public static string UserName { get; set; }     // user

public static string CompanyNameThai { get; set; }
public static string CompanyNameEng { get; set; }
public static string CompanyAbbr { get; set; }
public static string CompanyAddress { get; set; }
public static string CompanyTel { get; set; }
public static string CompanyFax { get; set; }
public static string CompanyEmail { get; set; }
public static string CompanyHomepage { get; set; }
public static string CompnayLogo { get; set; }
public static string ProgramVersion { get; set; }

//public static string CompanyName { get; set; }
//public static string VersionFms { get; set; }
//public static string UserEmail { get; set; }
//public static string UserTel { get; set; }
//public static string UserTelP { get; set; }
//public static string FaxDB { get; set; }

//--------------------------------------------------------------------------------------

//public static string UserName_Login { get; set; }
//public static string UserLogin { get; set; }
//public static string UserLoginID { get; set; }
//public static string UserLoginIDEMP { get; set; }
//public static string Department { get; set; }
//public static string UserID { get; set; }
//public static string IDEMP { get; set; }
//public static DateTime StartDate { get; set; }
//public static DateTime PassProdate { get; set; }
//public static bool PassPro { get; set; }
//public static bool PassYear { get; set; }
//public static bool SKIP { get; set; }
//public static int Leave01 { get; set; }
//public static int Leave02 { get; set; }
//public static DataClasses1DataContext db2 = new DataClasses1DataContext();

//public static void getPath()
//{
//    //
//    try
//    {
//        string Path = AppDomain.CurrentDomain.BaseDirectory;
//        Path = @"C:\Program Files\FMS\";
//        XElement Setting2 = XElement.Load(Path + "Setting.xml");
//        XElement xeAll2 = new XElement("NewSet2", from c1 in Setting2.Elements() select c1);
//        UserID = YOUR_USER"userLogin").First().Value.ToString();
//        UserLogin = UserID;
//        UserLoginIDEMP = "";
//        UserName_Login = UserLogin;
//    }
//    catch { }

//}

public static void GetSqlconn()
{
    string Conn;

    Conn = "Data Source=" + ServerName +
      "; Initial Catalog =" + DBName +
      "; Connection Timeout=0" +
      "; User Id =" + DBLogin +
      "; Password =" + DBPass +
      "; Integrated Security=" + Security;

    DBconnect = Conn;

}

public static void SetSqlConn(string uUserName
                              , string uUserPsss
                              , string uDBMS
                              , string uServerName
                              , string uDBName
                              , string uDBLogin
                              , string uDBPass)
{
    switch (uDBMS)
    {
        case "SQL Server":
              Provider = "SQLOLEDB";
              break;

    }
    ServerName = uServerName;
    DBLogin = uDBLogin;
    DBPass = uDBPass;
    Security = "True";
    DBName = uDBName;
    UserName = uUserName;
}
```
