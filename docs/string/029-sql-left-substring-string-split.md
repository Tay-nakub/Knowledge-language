---
title: "ตัดข้อความใน SQL (LEFT / SUBSTRING / STRING_SPLIT)"
category: string
tags: ["substring", "LEFT", "STRING_SPLIT", "sql"]
aliases: ["ตัดสติง", "ตัดสตริง", "ตัดคำ"]
languages: ["sql"]
source_rows: ["0.34", "3.15", "3.59"]
---

# ตัดข้อความใน SQL (LEFT / SUBSTRING / STRING_SPLIT)

> รวมจาก 3 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## การตัดสติงใน sql

```sql
SELECT LEFT('foobarbar', 5);
-> fooba

SELECT RIGHT('foobarbar', 4);
-> rbar

SELECT SUBSTRING('Quadratically',5);
-> ratically

SELECT SUBSTRING('foobarbar' FROM 4);
-> barbar

SELECT SUBSTRING('Quadratically',5,6);
-> ratica

SELECT SUBSTRING('Sakila', -3);
-> ila

SELECT SUBSTRING('Sakila', -5, 3);
-> aki

SELECT SUBSTRING('Sakila' FROM -4 FOR 2);
-> ki
```

## Sql server ตัดคำ substring

```sql
วิฑีที่ 1
Declare @products varchar(200) = 'Qty,Model,Description and Name,Unit,Other'
Declare @individual varchar(20) = null

WHILE LEN(@products) > 0
BEGIN
IF PATINDEX('%,%',@products) > 0
BEGIN
    SET @individual = SUBSTRING(@products, 0, PATINDEX('%,%',@products))
    SELECT @individual

    SET @products = SUBSTRING(@products, LEN(@individual + ',') + 1,
                                                 LEN(@products))
END
ELSE
BEGIN
    SET @individual = @products
    SET @products = NULL
    SELECT @individual
END
END

วิธีที่สอง
SELECT A.PONo,
    Split.a.value('.', 'VARCHAR(100)') AS Data

FROM
(
    SELECT PONo, CAST ('<M>' + REPLACE(RefItem, ',', '</M><M>') + '</M>' AS XML) AS Data
    FROM  tb_PurchaseOrder where RefItem <> '' and PONo='DS201201-00130'
) AS A CROSS APPLY Data.nodes ('/M') AS Split(a);
```

![ตัดข้อความใน SQL (LEFT / SUBSTRING / STRING_SPLIT)](../../images/029-sql-left-substring-string-split-1.png)

## Sql server ตัดคำ

STRING_SPLIT
substring

```sql
                                                                CREATE FUNCTION [dbo].[fnSplitString]
(
    @string NVARCHAR(MAX),
    @delimiter CHAR(1)
)
RETURNS @output TABLE(splitdata NVARCHAR(MAX)
)
BEGIN
    DECLARE @start INT, @end INT
    SELECT @start = 1, @end = CHARINDEX(@delimiter, @string)
    WHILE @start < LEN(@string) + 1 BEGIN
        IF @end = 0
            SET @end = LEN(@string) + 1

        INSERT INTO @output (splitdata)
        VALUES(SUBSTRING(@string, @start, @end - @start))
        SET @start = @end + 1
        SET @end = CHARINDEX(@delimiter, @string, @start)

    END
    RETURN
END

//select *from dbo.fnSplitString('Querying SQL Server','')
```
