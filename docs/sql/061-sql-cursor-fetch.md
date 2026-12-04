---
title: "วนลูปใน SQL ด้วย CURSOR / FETCH"
category: sql
tags: ["cursor", "fetch", "loop"]
aliases: ["foreach", "while"]
languages: ["sql"]
source_rows: ["2.15"]
---

# วนลูปใน SQL ด้วย CURSOR / FETCH

Sql

```sql
Declare @A varchar(10)
declare Process CURSOR for
--------------------------
select ITAsset from [tb_CutAsset] where DocNo = @DocNo
    --select A from dbo.A
--------------------------
open Process
FETCH NEXT FROM Process into @A
WHILE (@@FETCH_STATUS =0)
begin

      print @A
        FETCH NEXT FROM Process into @A
end
CLOSE Process;
DEALLOCATE Process;

////////////////////////////////////////////
Declare @A varchar(10)
declare @ITAsset varchar(15)
declare @AccNo varchar(20)
--    declare @ComName varchar(50)
declare @EmpID varchar(20)
declare @Remark_EQU varchar(100)
declare @Updateby varchar(50)
declare @CreateDate datetime
declare @ID        int
--
--declare @DocNo varchar(15)  set @DocNo = 'CUT201503-003'
declare Process CURSOR for
  select AccAsset,ITAsset,EMP_ID,Remark_EQU,CreateBy,EQU_ID,CreateDate from [tb_CutAsset] where DocNo = @DocNo
    open Process
    FETCH NEXT FROM Process into @AccNo,@ITAsset,@EmpID,@Remark_EQU,@Updateby,@ID,@CreateDate
    WHILE (@@FETCH_STATUS =0)
    begin
--              print @A
      print @AccNo
      print @ITAsset
      print @EmpID
      print @Remark_EQU
      print @Updateby
      print @ID
      print @CreateDate
        FETCH NEXT FROM Process into @AccNo,@ITAsset,@EmpID,@Remark_EQU,@Updateby,@ID,@CreateDate
end
CLOSE Process;
DEALLOCATE Process;
```
