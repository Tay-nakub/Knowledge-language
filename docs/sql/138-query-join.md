---
title: "ตัวอย่าง Query เงินเดือน (JOIN หลายตาราง)"
category: sql
tags: ["join", "select"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "ดึงข้อมูล", "คิวรี"]
languages: ["sql"]
source_rows: ["2.98"]
---

# ตัวอย่าง Query เงินเดือน (JOIN หลายตาราง)

```sql
SELECT m.EMP_Name+' '+m.EMP_SurNME as Name,r.DF_DESC,p.PRR_AMT,p.*  FROM [dbpayroll].[dbo].[PRRESULT] p
left join [dbpayroll].[dbo].[PRDEFTAB] r on p.PRR_DF=r.DF_KEY
left join [dbpayroll].[dbo].[EMPFILE] m on p.PRR_EMP=m.Emp_Key
where p.PRR_DF=15 order by p.PRR_KEY,p.PRR_EMP
```
