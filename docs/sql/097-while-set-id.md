---
title: "วนลูป WHILE เพื่อ Set ID"
category: sql
tags: ["while", "loop"]
aliases: ["foreach", "cursor", "fetch"]
languages: ["sql"]
source_rows: ["2.54"]
---

# วนลูป WHILE เพื่อ Set ID

```sql
select * from tb_Equipment
where ITAsset ='IT-1336'

DECLARE @c INT;
DECLARE @num INT;
DECLARE @IT varchar(3);
SET @c = 1333;
SET @num = 1;
SET @IT = 'IT-';

WHILE @num <= 389
BEGIN
SET @c = @c + 1;

    Declare @ID int
        declare Process CURSOR for

          select ID from tb_Equipment    where ITAsset is null
            open Process
            FETCH NEXT FROM Process into @ID
            WHILE (@@FETCH_STATUS =0)
            begin

--                       print @ID
--                       print @ITAsset
print @IT+ CONVERT(varchar(5),@c)
--
                 update [DB_ITAsset].[dbo].[tb_Equipment]
                    set ITAsset =@IT+ CONVERT(varchar(5),@c)
                    where ITAsset is null and ID = @ID

        break;
            FETCH NEXT FROM Process into @ID
            end
            CLOSE Process;
            DEALLOCATE Process;

SET @num = @num + 1;
END;
```
