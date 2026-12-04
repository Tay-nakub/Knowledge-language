---
title: "เรียก Stored Procedure (EXEC)"
category: sql
tags: ["stored procedure", "exec", "สโต"]
aliases: ["sp", "สโตร์"]
languages: ["sql"]
source_rows: ["2.45"]
---

# เรียก Stored Procedure (EXEC)

```sql
exec [sp_v_007_select_Stock_ADD]     --แบบไม่ส่งค่าใดเข้าไป
---------------------------------
Declare @GoodID int
Declare @GoodCode varchar(100)
declare Process CURSOR for
--------------------------
select GoodID,Goodcode from [DB_FMS_TEST].[dbo].[tb_007_V_CompareStock_Temp]
--select A from dbo.A
--------------------------
open Process
FETCH NEXT FROM Process into @GoodID,@GoodCode
WHILE (@@FETCH_STATUS =0)
begin
exec [sp_v_007_selectWinsTool_Update]  @GoodID,@GoodCode    -- แบบส่งค่าเข้าไปสองค่า
FETCH NEXT FROM Process into @GoodID,@GoodCode
end
CLOSE Process;
DEALLOCATE Process;
```
