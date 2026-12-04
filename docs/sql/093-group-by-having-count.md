---
title: "หาข้อมูลซ้ำด้วย GROUP BY + HAVING COUNT > 1"
category: sql
tags: ["group by", "having", "duplicate", "ซ้ำ"]
aliases: ["จัดกลุ่ม", "กรุป", "distinct"]
languages: ["sql"]
source_rows: ["2.50", "2.51", "2.55"]
---

# หาข้อมูลซ้ำด้วย GROUP BY + HAVING COUNT > 1

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Duplicate data, มากกว่า 1

```sql
  SELECT ItemNo
,COUNT(*) AS DuplicateCount
FROM
[tb_Item]
GROUP BY
YYYY,
Around
,ItemNo
HAVING
COUNT(*) > 1;
```

## การใช้ in sql

Group by จัดกลุ่มที่เหมือนกัน
และ Having  ใช้คู่กับ Count เสมอ

มากกว่า 1

```sql
        Declare @GoodCode varchar(150)
Declare @Toolno varchar(200)
Declare @CSTM varchar(200)
Declare @PrevcompNo varchar(200)
Declare @compNo varchar(200)
Declare @NextcompNo varchar(200)
declare Process CURSOR for

select CSTM,ToolNo,PrevcompNo,NextcompNo,compNo  from [DB_FMS_TEST].[dbo].v_ToolMaintenance M
    where M.toolno in  (select  toolno  from [DB_FMS_TEST].[dbo].v_ToolMaintenance M  group by Toolno having count(toolno) > 1 )
open Process
FETCH NEXT FROM Process into @CSTM,@ToolNo,@PrevcompNo,@NextcompNo,@compNo
WHILE (@@FETCH_STATUS =0)
begin

update [dbo].[tb_007_V_CompareStock_Temp]
set     CSTM = case when CSTM = '' then @CSTM else CSTM +','+ @CSTM end
,PrevcompNo = case when PrevcompNo = '' then @PrevcompNo else PrevcompNo +','+ @PrevcompNo end
,NextcompNo = case when NextcompNo = '' then @NextcompNo else NextcompNo +','+ @NextcompNo end
,compNo =case when compNo = '' then @compNo else compNo +','+ @compNo end
where GoodCode = @Toolno
FETCH NEXT FROM Process into @CSTM,@ToolNo,@PrevcompNo,@NextcompNo,@compNo
end
CLOSE Process;
DEALLOCATE Process;
```

## การใช้ Group และ Having ใน sql

ซ้ำ

```sql
select * from tb_equipment
where AccNo in  (select  AccNo  from tb_equipment  group by AccNo having count(AccNo) > 1 )
```
