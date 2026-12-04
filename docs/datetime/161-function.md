---
title: "Function ข้ามวันหยุด / หาวันส่งของจริง"
category: datetime
tags: ["holiday", "working day", "function"]
aliases: ["insert", "เพิ่ม", "add", "บันทึก", "save", "weekend", "เสาร์อาทิตย์"]
languages: ["csharp", "sql"]
source_rows: ["3.3", "3.4", "3.5"]
---

# Function ข้ามวันหยุด / หาวันส่งของจริง

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Function ข้ามวันหยุด

ฟังก์ชันข้ามวันหยุด

```sql
-ฟังกชั่นที่ 1   ฟังกชั่นเช็ควันหยุด โดยส่งวันแรกและวันสุดท้าย เข้าไป จะได้จำนวนวันหยุดที่อยู่ในช่วงวันดังกล่าว
-หมายเหตุ ต้องเอาจำนวนที่คืนค่าไปส่งเข้า ฟังกชันที่ 2 เพื่อหาว่าวันที่ข้ามวันหยุดแล้ว คือวันที่เราสามารถเลือกได้
-------ฟังก์ชันที่ 1---------------

USE [DB_Main]
GO
/****** Object:  UserDefinedFunction [dbo].[CheckCross_Holiday]    Script Date: 07/27/2016 10:32:41 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

ALTER FUNCTION [dbo].[CheckCross_Holiday]
(
@beginDate datetime,
@endDate datetime
)
RETURNS int
AS
begin

 --declare @beginDate datetime set @beginDate=GETDATE()
 --declare @endDate datetime set @endDate=GETDATE()+6

 --print @endDate

declare @Date1 datetime ----set @Date1=Convert(datetime,'2016-06-04 18:20:50.317')
declare @c int
declare @i int
declare @ic int set @ic=0
declare @Year varchar(10) --set @Year=YEAR(@Date1)
declare @MMM varchar(10) --set @MMM=''
declare @MM int --set @MM=MONTH(@Date1)
declare @Day varchar(3) --set @Day=DAY(@Date1)

While @beginDate <= @endDate
Begin

set @Date1=@beginDate
--print @Date1
----------------------
--set @i=0

--        while(@i=0)
--            begin

                set @Year=YEAR(@Date1)
                set @MMM=''
                set @MM=MONTH(@Date1)
                set @Day=DAY(@Date1)
                select @MMM=dbo.get_MonthTH(@MM)

                if len(@Day)=1
                    set @Day='0'+@Day

                select  @c=count(id) from [DB_FMS_TEST].dbo.tb_z_DayEnd where YYYY=@Year and MM=@MMM and Dayend like '%'+@Day+'%'
                if ISNULL(@c,0)>0
                    begin
                        set @ic=@ic+1

                    end
                    set @i=1

            --end

Set @beginDate = DateAdd(Day, 1, @beginDate)
End
--print @ic

return isnull(@ic, 0)

END
```

## Function ข้ามวันหยุด

หาวันที่ส่งของจริงๆ

```sql
-------------ฟังก์ชันที่ 2 -----------------------
USE [DB_Main]
GO
/****** Object:  UserDefinedFunction [dbo].[CheckLeave_Holiday]    Script Date: 07/27/2016 10:41:19 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

ALTER FUNCTION [dbo].[CheckLeave_Holiday]
(
@Date1 datetime
)
RETURNS datetime
AS
begin

--declare  @Date1  datetime set @Date1='2016-06-04 18:20:50.317'
---------

declare @c datetime
declare @i int set @i=0
declare @Year varchar(10) set @Year=YEAR(@Date1)
declare @MMM varchar(10) set @MMM=''
declare @MM int set @MM=MONTH(@Date1)
declare @Day varchar(3) set @Day=DAY(@Date1)

--

--select * from tb_MasterCalendar where [Year]=@Year and [Month]=@MMM and [Holiday] like '%'+@Day+'%'

while(@i=0)
begin
    set @Year=YEAR(@Date1)
    set @MMM=''
    set @MM=MONTH(@Date1)
    set @Day=DAY(@Date1)
     select @MMM=dbo.get_MonthTH(@MM)
    if len(@Day)=1
        set @Day='0'+@Day

    select  @c=count(id) from [DB_FMS_TEST].dbo.tb_z_DayEnd where [YYYY]=@Year and [MM]=@MMM and [Dayend] like '%'+@Day+'%'
    if ISNULL(@c,0)=0
        begin
            set @i=1
            set @c=@Date1
            --print '00'
        end
    else
        begin
            set @Date1=@Date1+1
            --print 'xx'
        end
end

return isnull(@c, @Date1)
END

///-----ตัวอย่าง-----ใน DB_FACTORY2
get_CheckCross_Holiday_A
get_CheckCross_Holiday_B

ตัวอย่าง ข้ามวันหยุดเพิ่ม
select ToMaekrDate as a,Duedate
,isnull((select DB_FMS_TEST.dbo.[Check_Holiday](dt.ToMaekrDate+14)),null) as CossDate1 ---ไม่ข้ามเสาร์อาทิตย์
,isnull((select DB_FMS_TEST.dbo.[get_CheckCross_Holiday_A](dt.ToMaekrDate,dt.ToMaekrDate+14)),0) as HolidayDays
,isnull((select DB_FMS_TEST.dbo.[Check_Holiday](dt.ToMaekrDate+14
    +isnull((select DB_FMS_TEST.dbo.[get_CheckCross_Holiday_A](dt.ToMaekrDate,dt.ToMaekrDate+14)),0))),null) as CossDate2 ---ข้ามวันหยุด --ถ้าตกวันหยุดอีกจะนับเพื่อไปข้ามอีกครั้ง
,isnull((select DB_FMS_TEST.dbo.[get_CheckCross_Holiday_B](dt.ToMaekrDate+14
    +isnull((select DB_FMS_TEST.dbo.[get_CheckCross_Holiday_A](dt.ToMaekrDate,dt.ToMaekrDate+14)),0))),null) as CossDate3 ----ข้ามวันหยุด ถ้าตกวันหยุดอีกจะเลือนไปวันธรรมดา แต่ไม่นำไปบวกรวมเพื่อข้ามวันหยุดอีกรอบ

,*
from  [tb_QaClaim] dt
```

## ตัวอย่าง ข้ามวันหยุดเพิ่ม

ฟังก์ชันหาวันทำงานที่เป็นจันทร์-ศุกร์ เท่านั่น ถ้าเจอวันทำงานวันเสาร์ จะบอกเพิ่ม เท่ากับจำนวนวันที่เจอ

```csharp
[DB_FACTORY2].dbo.[get_CheckCross_Holiday_C]

isnull((select DB_FACTORY2.dbo.[get_CheckCross_Holiday_D](วันที่เริ่มต้น[Date],จำนวนวันที่จะข้าม[Int])),null)
```
