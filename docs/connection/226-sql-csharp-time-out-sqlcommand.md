---
title: "รัน SQL จาก C# แบบไม่ Time out (SqlCommand)"
category: connection
tags: ["SqlCommand", "timeout", "SqlConnection"]
aliases: ["datetime", "date", "วันที่", "วันเดือนปี", "เวลา", "timespan"]
languages: ["csharp"]
source_rows: ["3.70"]
---

# รัน SQL จาก C# แบบไม่ Time out (SqlCommand)

Query

```csharp
private void LoadData_comp()
{
    this.Cursor = Cursors.WaitCursor;
    string Conn_comp = "Data Source=" + ConnectDB.ConnectDB.server +
          "; Initial Catalog =" + ConnectDB.ConnectDB.dbname +
          "; Connection Timeout=0" +
          "; User Id =" + ConnectDB.ConnectDB.Userdb +
          "; Password =" + ConnectDB.ConnectDB.PassDb +
          "; Integrated Security=false";

    SqlConnection sqlConnection1 = new SqlConnection(Conn_comp);
    sqlConnection1.Open();
    //bool IsWhere = false;
    try
    {
        //string SQL = "";

        SqlCommand cmd = new SqlCommand();
        SqlDataReader reader;
        cmd.CommandText = "Sp_rpt_001_C01_RMForPlan_Cal_0Ini";
        cmd.Parameters.Add("@Year", ddYear.Text);
        cmd.Parameters.Add("@Around", ddPeriod.Text);
        cmd.Parameters.Add("@UpdateBy", ConnectDB.ConnectDB.user);
        cmd.Connection = sqlConnection1;
        cmd.CommandType = CommandType.StoredProcedure;
        cmd.CommandTimeout = 0;
        cmd.ExecuteNonQuery();   //ไม่เอาคำตอบ

        //reader = cmd.ExecuteReader(); //เอาคำตอบ
    }
    catch (Exception ex) { dbclass.Error(ex, this.Name); }
    finally
    {
        sqlConnection1.Close(); dbclass.ClearMemory();
        this.Cursor = Cursors.Default;
    }
}
```
