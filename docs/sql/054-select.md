---
title: "SELECT แล้วเก็บค่าลงตัวแปร"
category: sql
tags: ["declare", "variable", "select"]
aliases: ["ดึงข้อมูล", "query", "คิวรี"]
languages: ["sql"]
source_rows: ["2.8"]
---

# SELECT แล้วเก็บค่าลงตัวแปร

```sql
select  @AccNo = AsstCode
,@AccDesc = AsstName
,@PurchaseDate = PrchDate
,@Price = AsstPrce
,@Invoice = TaxxNoxx
,@Qty = AsstQtyx
--            ,@Maker = (select N.SuplName
--                            from [dbasset_comp].[dbo].[FASupl] N
--                            where N.SuplCode=F.SuplCode )
from dbasset_comp.dbo.FAAsst  WHERE PayxNoxx = @ITAsset
```
