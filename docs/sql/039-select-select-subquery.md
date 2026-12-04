---
title: "SELECT ซ้อน SELECT (Subquery)"
category: sql
tags: ["subquery", "declare"]
aliases: ["ดึงข้อมูล", "คิวรี"]
languages: ["sql"]
source_rows: ["1.0"]
---

# SELECT ซ้อน SELECT (Subquery)

```sql
    declare @Return varchar(50)        --Show ค่าที่ได้
   declare @Check varchar(10)        --เก็บปีเดือนปัจจุบัน เพื่อไปเปรียบเทียบ
   set @Check=left(Convert(varchar(20),getdate(),112),6)

if ( select count(*) from [tb_02Req_ITServiceRequisition]   where YMReqNo = @Check ) > 0
   begin
        select isnull(   ( 'IT'+@Check+'-'+  cast(MAX(cast(RIGHT(ReqNo, 3) as int)) + 1 as varchar(3)) )
              ,'') as 'ReqNumber'
        from [tb_02Req_ITServiceRequisition]
        where YMReqNo = @Check
   end
else
begin
     set  @Return = 'IT' + @Check + '-001'
     select @Return as 'ReqNumber'
end
```
