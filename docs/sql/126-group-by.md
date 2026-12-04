---
title: "GROUP BY ตามเดือน"
category: sql
tags: ["group by", "month"]
aliases: ["จัดกลุ่ม", "กรุป", "having"]
languages: ["sql"]
source_rows: ["2.86"]
---

# GROUP BY ตามเดือน

```sql
select count(*)
from comp_factory2.dbo.tb_PurchaseOrder PD
where PD.OrderDate < dateadd(day,1,@AdOff)
group by DATEADD(dd, 0, DATEDIFF(MM, 0, OrderDate))

MM =เดือน
dd = วัน
yy = ปี

หรือ
select  cast(MONTH(OrderDate) as varchar(2)) + '-' + cast(YEAR(OrderDate) as varchar(4)) as [Month]
,count(*)as Item
,sum(Total)as Cost
from comp_factory2.dbo.tb_PurchaseOrder PD
where PD.OrderDate < dateadd(day,1,@AdOff)
group by cast(MONTH(OrderDate) as varchar(2)) + '-' + cast(YEAR(OrderDate) as varchar(4))
```
