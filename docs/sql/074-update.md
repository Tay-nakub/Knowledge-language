---
title: "UPDATE ข้อมูลจากอีกตารางหนึ่ง"
category: sql
tags: ["update", "join"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "แก้ไข", "อัพเดต"]
languages: ["sql"]
source_rows: ["2.31", "3.9"]
---

# UPDATE ข้อมูลจากอีกตารางหนึ่ง

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## Update จาก table หนึ่ง ไปยัง table หนึ่ง

```sql
UPDATE [DB_ITAsset].[dbo].[tb_Equipment]
SET
    [IDGroup] = (select GrupCode
                     from dbasset_comp.dbo.FAAsst
                     where AsstCode = AccNo)

UPDATE [DB_ITAsset].[dbo].[tb_Equipment]
      SET
          [StatusGroup] = (select [StatusGroup]
                           from [DB_ITAsset_Restore12052015].[dbo].[tb_Equipment]
                           where ID = [DB_ITAsset].[dbo].[tb_Equipment].ID )
WHERE StatusGroup <> 'Cut Off'
```

## Update  table โดยเรียก อีก table หนึ่ง   SQL

```sql
update tb_PurchaseReq_Detail set
RCStatus= P.B
,ReceiveBy=P.C
,ReceiveDate=P.D
,    RemarkPurchase=P.E
,[Status]=P.F
,Acknowledge =P.G
from DB_FMS_TEST.dbo.AD P
where p.a = tb_PurchaseReq_Detail.id
```
