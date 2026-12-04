---
title: "Collation Thai_CI_AI (เทียบข้อความไทย)"
category: sql
tags: ["collate", "Thai_CI_AI"]
aliases: []
languages: ["sql"]
source_rows: ["3.10"]
---

# Collation Thai_CI_AI (เทียบข้อความไทย)

```sql
SELECT  --PL.PORHSEQ as RefidPONo
 PL.GLACEXPENS as AccountNo
 ,PL.PORLREV as LineNumber
,PH.PONUMBER as PONo

from JATHDAT.dbo.POPORL PL
left join JATHDAT.dbo.POPORH1 PH on PL.PORHSEQ = PH.PORHSEQ
left join DB_Main.dbo.tb_PurchaseOrder_Detail PD on (PD.RefPONo = CONVERT(varchar(50),PH.PONUMBER) collate Thai_CI_AI)
where PH.PORHSEQ = 20801
```
