---
title: "แปลง varchar เป็น int เพื่อเทียบวันที่ (CAST)"
category: datetime
tags: ["cast", "convert", "sql"]
aliases: ["datetime", "date", "วันเดือนปี", "เวลา", "time", "timespan"]
languages: ["sql"]
source_rows: ["2.110"]
---

# แปลง varchar เป็น int เพื่อเทียบวันที่ (CAST)

เพื่อหา Datetime
โดยใช้การเปรียบเทียบแบบ int

ใช้ การแปลง แบบ cast(แปลงเป็นอะไร( ข้อมูลที่จะแปลง) varchar(4))

```sql
declare @yyyy  varchar(30) set @yyyy ='2016'
declare @Month varchar(30) set @Month ='02'
declare @CreateDate datetime set @CreateDate = getdate()
declare @CreateBy varchar(30) set @CreateBy = 'user'
declare @Remain_All int set @Remain_All = 0

select @Remain_All = count(*) from  comp_itasset.dbo.tb_02Req_ITServiceRequisition I
where ([Status] = 'In Process' or [Status] = 'Waiting')
and ReqName = 'Programming'
and cast(cast(YEAR(ReceiveDate) as varchar(4)) + right('00' + cast(MONTH(ReceiveDate) as varchar(2)), 2) as int) <=  cast(@yyyy + @Month as int)
--and convert(int,(convert(varchar(2),I.ReceiveDate,))) = convert(int,@yyyy)+convert(int,@Month)
--    --and (convert(int,(convert(varchar(4),I.ReceiveDate,112))) = convert(int,@yyyy))

select @Remain_All
```
