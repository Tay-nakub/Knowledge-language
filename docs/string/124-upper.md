---
title: "แปลงตัวอักษรเป็นตัวพิมพ์ใหญ่ (UPPER)"
category: string
tags: ["upper", "uppercase", "sql"]
aliases: ["report", "รายงาน", "crystal", "rpt", "print", "ปริ้น"]
languages: ["sql"]
source_rows: ["2.84"]
---

# แปลงตัวอักษรเป็นตัวพิมพ์ใหญ่ (UPPER)

```sql
USE [DB_ITAsset]
GO
/****** Object:  UserDefinedFunction [dbo].[Get_Stock]    Script Date: 9/21/2015 2:24:29 PM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
create FUNCTION [dbo].[Get_ToUpper]
(
@InputString varchar(100)
)
RETURNS VARCHAR(100)
AS
BEGIN
--declare @InputString  varchar(50)  set @InputString =  'user.'
DECLARE @Index          INT
DECLARE @Char           CHAR(1)
DECLARE @PrevChar       CHAR(1)
DECLARE @OutputString   VARCHAR(255)

SET @OutputString = LOWER(@InputString)
SET @Index = 1

WHILE @Index <= LEN(@InputString)
BEGIN
    SET @Char     = SUBSTRING(@InputString, @Index, 1)
    SET @PrevChar = CASE WHEN @Index = 1 THEN ' '
                         ELSE SUBSTRING(@InputString, @Index - 1, 1)
                    END

    IF @PrevChar IN (' ', ';', ':', '!', '?', ',', '.', '_', '-', '/', '&', '''', '(')
    BEGIN
        IF @PrevChar != '''' OR UPPER(@Char) != 'S'
            SET @OutputString = STUFF(@OutputString, @Index, 1, UPPER(@Char))
    END

    SET @Index = @Index + 1
END
--select @OutputString
RETURN @OutputString

END
```
