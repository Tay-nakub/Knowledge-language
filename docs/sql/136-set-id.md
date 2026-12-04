---
title: "Set ID ให้รันตามลำดับ"
category: sql
tags: ["running number", "update"]
aliases: ["แก้ไข", "อัพเดต", "เลขลำดับ", "run number", "row_number", "ลำดับที่"]
languages: ["sql"]
source_rows: ["2.96"]
---

# Set ID ให้รันตามลำดับ

```sql
declare @Item_p varchar(50) set @Item_p = ''
DECLARE @c INT SET @c = 1
  Declare @ID int
      declare Process CURSOR for

        SELECT Item FROM DB_FACTORY2.dbo.Table1_maker_Vender
          open Process
          FETCH NEXT FROM Process into @Item_p
          WHILE (@@FETCH_STATUS =0)
          begin

              update DB_FACTORY2.dbo.Table1_maker_Vender
                  set id =  @c
              where Item =@Item_p
              SET @c = @c + 1;

          FETCH NEXT FROM Process into @Item_p
          end
          CLOSE Process;
          DEALLOCATE Process;
```
