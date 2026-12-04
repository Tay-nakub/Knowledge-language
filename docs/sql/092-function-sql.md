---
title: "สร้าง Function ใน SQL"
category: sql
tags: ["function", "create function"]
aliases: []
languages: ["sql"]
source_rows: ["2.49"]
---

# สร้าง Function ใน SQL

```sql
USE [DB_FMS_TEST]
GO
/****** Object:  UserDefinedFunction [dbo].[CheckTool_ITSerial]    Script Date: 04/23/2015 17:27:44 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

alter FUNCTION [dbo].[f_007_CompareStock_compNo]
(
  @toolno varchar(200)
)
RETURNS varchar(200)
AS
BEGIN

-------------

Declare @compno varchar(200) set @compno=''
Declare @compno1 varchar(10)

declare Process CURSOR for
select compno from v_ToolMaintenance M where toolno = @toolno
open Process
FETCH NEXT FROM Process into @compno1
WHILE (@@FETCH_STATUS =0)
begin
        if(@compno = '')
            set @compno = @compno1
        else
            set @compno = @compno + ',' + @compno1

        FETCH NEXT FROM Process into @compno1
end
CLOSE Process;
DEALLOCATE Process;
return @compno
END
```
