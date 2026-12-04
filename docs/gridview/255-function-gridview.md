---
title: "Function เพิ่มแถวลง GridView"
category: gridview
tags: ["add row", "function"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "insert", "add", "บันทึก", "save", "row", "บรรทัด", "บันทัด"]
languages: ["csharp"]
source_rows: ["3.101"]
---

# Function เพิ่มแถวลง GridView

Add dgv
Function add gridview

```csharp
private void Add_gridveiw(object Row
       , object dgvSeq
       , object dgvEMPID
        , object dgvUSER_NAME
       , object dgvMidName
        , object dgvPartlist
        , object dgvJobNo
        , object dgvid
        , object dgvEdit
        , object dgvDrawingNo
        , object dgvProcessName
        , object dgvAbbr
        , object dgvTarget_time
        , object dgvPC
        , object dgvWorking_time
        , object dgvProblem
        , object dgvworkday

)
     {
         try
         {
             GridViewRowInfo ee = dgvData.Rows.AddNew();
             ee.Cells["No"].Value = Row;
             ee.Cells["dgvSeq"].Value = dgvSeq;
             ee.Cells["dgvEMPID"].Value = dgvEMPID;
             ee.Cells["dgvUSER_NAME"].Value = dgvUSER_NAME;
             ee.Cells["dgvMidName"].Value = dgvMidName;
             ee.Cells["dgvPartlist"].Value = dgvPartlist;
             ee.Cells["dgvJobNo"].Value = dgvJobNo;
             ee.Cells["dgvid"].Value = dgvid;
             ee.Cells["dgvEdit"].Value = dgvEdit;
             ee.Cells["dgvDrawingNo"].Value = dgvDrawingNo;
             ee.Cells["dgvProcessName"].Value = dgvProcessName;
             ee.Cells["dgvAbbr"].Value = dgvAbbr;
             ee.Cells["dgvTarget_time"].Value = dgvTarget_time;
             ee.Cells["dgvPC"].Value = dgvPC;
             ee.Cells["dgvWorking_time"].Value = dgvWorking_time;
             ee.Cells["dgvProblem"].Value = dgvProblem;
             ee.Cells["dgvworkday"].Value = dgvworkday;
         }
         catch (Exception ex) { MessageBox.Show(ex.Message); }
     }

Or

GridViewDataRowInfo rowInfo = new GridViewDataRowInfo(this.radGridView1.MasterView);
rowInfo.Cells[0].Value = "GridViewDataRowInfo";
rowInfo.Cells[1].Value = 11.4;
rowInfo.Cells[2].Value = DateTime.Now.AddDays(5);
rowInfo.Cells[3].Value = true;
radGridView1.Rows.Add(rowInfo);

Or insert index 2

GridViewDataRowInfo dataRowInfo = new GridViewDataRowInfo(this.radGridView1.MasterView);
dataRowInfo.Cells[0].Value = "Inserted Row";
dataRowInfo.Cells[1].Value = 1156.54;
dataRowInfo.Cells[2].Value = DateTime.Now.AddDays(14);
radGridView1.Rows.Insert(2, dataRowInfo);
```
