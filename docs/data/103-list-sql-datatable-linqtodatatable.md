---
title: "แปลง List จาก SQL เป็น DataTable (LINQToDataTable)"
category: data
tags: ["DataTable", "LINQ", "BaseClass"]
aliases: ["ลิงค์", "data table", "datable"]
languages: ["csharp"]
source_rows: ["2.62", "2.63"]
---

# แปลง List จาก SQL เป็น DataTable (LINQToDataTable)

```csharp
public static DataTable LINQToDataTable<T>(IEnumerable<T> varlist)
{
    DataTable dtReturn = new DataTable();

    // column names
    PropertyInfo[] oProps = null;

    if (varlist == null) return dtReturn;

    foreach (T rec in varlist)
    {
        // Use reflection to get property names, to create table, Only first time, others         will follow
        if (oProps == null)
        {
            oProps = ((Type)rec.GetType()).GetProperties();
            foreach (PropertyInfo pi in oProps)
            {
                Type colType = pi.PropertyType;

                if ((colType.IsGenericType) && (colType.GetGenericTypeDefinition()
                == typeof(Nullable<>)))
                {
                    colType = colType.GetGenericArguments()[0];
                }

                dtReturn.Columns.Add(new DataColumn(pi.Name, colType));
            }
        }

        DataRow dr = dtReturn.NewRow();

        foreach (PropertyInfo pi in oProps)
        {
            dr[pi.Name] = pi.GetValue(rec, null) == null ? DBNull.Value : pi.GetValue
            (rec, null);
        }

        dtReturn.Rows.Add(dr);
    }
    return dtReturn;
}

//// นอก base class
DataTable DTtable = null;//ประกาศตัวรับ
var G = (from a in GetData.SP_Req_2015_ITService_BorrowSelect(txtReqNo.Text, txtEMPID.Text, 1) select a).ToList();//เรียก sql

DTtable = BaseClass.LINQToDataTable(G);//ส่งlist ไปแปลง เป็น datatable
//MessageBox.Show(Convert.ToString( DTtable.Rows.Count));
//foreach (DataRow aa in DTtable.Rows)
//{
//    MessageBox.Show(aa["ITAsset"].ToString());
//}
```

```csharp
(browseEdit.Dialog as OpenFileDialog).Filter = "Image|*.jpg;*.png;*.jpeg"; //การกำหนดว่าต้องการให้สามารถเปิด file รูปใดได้บ้าง
```
