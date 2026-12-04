---
title: "List of object"
category: data
tags: ["List", "class", "object"]
aliases: []
languages: ["csharp"]
source_rows: ["3.75"]
---

# List of object

```csharp
https://stackoverflow.com/questions/27448455/define-a-list-of-objects-in-c-sharp

private void LoadData_Stored()
{
    try
    {
        this.Cursor = Cursors.WaitCursor;
        string PRNo = txtPRNo.Text;
        string Maker = txtMaker.Text;
        string ReqBy = txtReqBy.Text;
        string Type = cboType.Text;
        string Department = cboDepartment.Text;
        string Status = ddlStatus.Text;
        cbSelectAll.Checked = false;

        Boolean ReqDate = false; ReqDate = cbReqDate.Checked;
        string DTBegin_s = "";
        string DTEnd_s = "";
        if (ReqDate)
        {
            if (DTBegin.Text == "" || DTEnd.Text == "")
            {
                DTBegin_s = DateTime.Today.ToString("yyyyMMdd", new CultureInfo("en-US"));
                DTEnd_s = DateTime.Today.ToString("yyyyMMdd", new CultureInfo("en-US"));
            }
            else
            {
                DTBegin_s = DTBegin.Value.ToString("yyyyMMdd", new CultureInfo("en-US"));
                DTEnd_s = DTEnd.Value.ToString("yyyyMMdd", new CultureInfo("en-US"));
            }
        }
        //Boolean ReceiveDate = false; ReceiveDate = cbReceiveDate.Checked;
        string DTBeginReceive_s = "";
        string DTEndReceive_s = "";
        //if (ReceiveDate)
        //{
        //    if (DTBeginReceive.Text == "" || DTEndReceive.Text == "")
        //    {
        //        DTBeginReceive_s = DateTime.Today.ToString("yyyyMMdd");
        //        DTEndReceive_s = DateTime.Today.ToString("yyyyMMdd");
        //    }
        //    else
        //    {
        //        DTBeginReceive_s = DTBeginReceive.Value.ToString("yyyyMMdd");
        //        DTEndReceive_s = DTEndReceive.Value.ToString("yyyyMMdd");
        //    }
        //}

        //this.Invoke(new MethodInvoker(() =>
        //{
            dgvData.Rows.Clear();
        using (var getDb = new dbStoreClass.DataClasses1DataContext(ConnectDB.ConnectDB.dbconnection))
        {
            var G = (from ix in getDb.A8_Select_PurchaseReq_ViewPR(PRNo, Maker, ReqBy, DTBegin_s, DTEnd_s, Type, Department, Status, DTBeginReceive_s, DTEndReceive_s) select ix).ToList();//.OrderBy(c => c.PRNo).ToList();
            if (G.Count > 0)
            {
                dgvData.DataSource = G;
                dbclass.SetRowNo1(dgvData);

                progressBar2.Visible = true;
                progressBar2.Maximum = 100;
                progressBar2.Minimum = 1;
                int icount = 1;
                int cc = dgvData.Rows.Count();
                progressBar2.Maximum = cc;

                foreach (GridViewRowInfo rowInfo in dgvData.Rows)//datagridview save ที่ละแถว
                {
                    if ((dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Completed")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Reject PR")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Partial Receive")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Received")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Completed Issue PO")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Waiting Approve PR")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Waiting Receive PR")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Waiting PO")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Waiting Approve PO")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Waiting Set AccCode")
                        || (dbclass.TSt(rowInfo.Cells["dgvStatus"].Value) == "Waiting Check PR")
                        )
                        rowInfo.Cells["dgvS"].ReadOnly = true;
                    else
                        rowInfo.Cells["dgvS"].ReadOnly = false;

                    progressBar2.Value = icount;
                    icount = icount + 1;
                    progressBar2.PerformStep();
                }
                progressBar2.Value = cc;
            }
            progressBar2.PerformStep();
            progressBar2.Visible = false;
            //}));
        }
    }
    catch (Exception ex)
    {
        dbclass.Error(ex.Message);
        dbclass.Add_Errorlog(ex.Message, this.Name);
        dbclass.ClearMemory();
    }

    finally
    {
        dbclass.ClearMemory();
        this.Cursor = Cursors.Default;
    }
}
class obj
{
    public string key { get; set; }
    public object value { get; set; }
}
private object Exec_Query(string TypeReturn,string Stored, List<obj> value)
{
    object re = null;
    try
    {
        string Conn_comp = "Data Source=" + ConnectDB.ConnectDB.server +
            "; Initial Catalog =" + ConnectDB.ConnectDB.dbname +
            "; Connection Timeout=0" +
            "; User Id =" + ConnectDB.ConnectDB.Userdb +
            "; Password =" + ConnectDB.ConnectDB.PassDb +
            "; Integrated Security=false";

        SqlConnection sqlConnection1 = new SqlConnection(Conn_comp);
        sqlConnection1.Open();

        SqlCommand cmd = new SqlCommand();
        //SqlDataReader reader;
        cmd.CommandText = Stored;//"A8_Select_PurchaseReq_ViewPR";
        //cmd.Parameters.Add("@PRNo", PRNo);
        if (value.Count > 0)
        {

        }
        else
            return re;

        cmd.Connection = sqlConnection1;
        cmd.CommandType = CommandType.StoredProcedure;
        cmd.CommandTimeout = 0;
        if (TypeReturn == "NonReturn")
            cmd.ExecuteNonQuery();   //ไม่เอาคำตอบ
        else
        {
            SqlDataAdapter adp = new SqlDataAdapter(cmd);
            DataSet ds = new DataSet();
            ds.Clear();
            adp.Fill(ds);
            //reader = cmd.ExecuteReader(); //เอาคำตอบ
            //dgvData.DataSource = null;
            if (ds.Tables[0].Rows.Count > 0)
            //if (reader.HasRows)
            {
                re = ds.Tables[0];
                //dgvData.DataSource = ds.Tables[0];
                sqlConnection1.Close();
            }
        }
    }catch(Exception ex) { MessageBox.Show(ex.Message); }

        return re;
}
private void LoadData_Exec2()
{
    try
    {
        List<obj> value = new List<obj> {
        new obj { key = "@PRNo", value = "" },
        new obj { key = "@Maker", value = "" },
        new obj { key = "@ReqBy", value = "" },
        new obj { key = "@DTBegin", value = "" },
        new obj { key = "@DTEnd", value = "" },
        new obj { key = "@Type", value = "" },
        new obj { key = "@Department", value = "" },
        new obj { key = "@Status", value = "" },
        new obj { key = "@DTBeginReceive", value = "" },
        new obj { key = "@DTEndReceive", value = "" },
    };
        object var = Exec_Query("Return", "A8_Select_PurchaseReq_ViewPR", value);

    }
    catch(Exception ex) { MessageBox.Show(ex.Message); }
}
```
