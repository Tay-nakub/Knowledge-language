---
title: "ทำให้ Query เร็วขึ้นด้วย OPTION (RECOMPILE)"
category: sql-admin
tags: ["performance", "recompile"]
aliases: ["select", "ดึงข้อมูล", "คิวรี", "slow", "ช้า", "ความเร็ว"]
languages: ["sql"]
source_rows: ["3.24"]
---

# ทำให้ Query เร็วขึ้นด้วย OPTION (RECOMPILE)

```sql
OPTION (RECOMPILE)  เอาไว้บรรทันสุดท้าย

ตัวอย่าง
USE [DB_SHINKOWEL]
declare @PRNo nvarchar(50) set @PRNo =''
declare @CSTMNo nvarchar(50) set @CSTMNo =''
declare @chkDelivery bit set @chkDelivery = 0
declare @DeliveryTime datetime set @DeliveryTime = '10/20/2016'
declare @RefPONO  nvarchar(50) set @RefPONO=''
declare @OrderFlag  nvarchar(50) set @OrderFlag=''
declare @Status nvarchar(50) set @Status =''
declare @CreateBy nvarchar(50) set @CreateBy =''
declare @dtStart datetime set @dtStart ='1/1/2014'
declare @dtEnd datetime set @dtEnd ='11/19/2016'
declare @CSTMName nvarchar(150) set @CSTMName ='juthawan'
declare @PartNo nvarchar(150) set @PartNo =''
declare @PartName nvarchar(150) set @PartName =''
declare @Model nvarchar(150)     set @Model =''

if isnull(@PRNo,'')=''
    set @PRNo=null

if isnull(@CSTMNo,'')=''
    set @CSTMNo =null

if isnull(@Status,'')=''
    set @Status =null

if isnull(@CreateBy,'')=''
    set @CreateBy=null

if isnull(@OrderFlag,'')=''
    set @OrderFlag =null

if isnull(@CSTMName,'') =''
    set @CSTMName =null

if isnull(@PartNo,'')=''
    set @PartNo =null

if isnull(@PartName,'')=''
    set @PartName =null

if isnull(@Model,'')=''
    set @Model =null

SELECT
  H.[id]
 ,H.[CSTMNo]
 ,C.NameEng as CSTMName
 ,H.CSTMBy
 ,H.[ReqNo]
 ,case when H.[ReqTo] = 'Production' and OrderFlag =1 then 'Product Request Sheet'
       when H.[ReqTo] = 'Production' and OrderFlag =0 then 'Product Review Sheet'
       when H.[ReqTo] = 'Stock Room' then 'Stock Order Sheet'
       else H.[ReqTo] end as ReqType
 ,case when H.[ReqTo] = 'Stock Room' or H.[ReqTo] ='Stock Order Sheet' then 'Stock Room'
       else 'Production' end as ReqTo
 ,D.[No]
 ,D.[CodeNo]
 ,D.[PartNo]
 ,D.[PartName]
 ,D.[Model]
 ,D.[Qty]
 ,D.[Unit]
 ,D.[PcsUnit]
 ,D.[StockQty]
 ,H.[SaleIncharge]
 ,H.[DeliveryTime]
,isnull((select  top 1 case when ConfirmDeliveryTime is null then '' else convert(varchar(20),ConfirmDeliveryTime,106) end  from tb_ProductionList  P where P.ReqNo = H.ReqNo),'') as ConfirmDeliveryTime
 ,H.[RefPONo]
 ,H.[VenderQuotation]
 , case when H.[Status] ='Process'
             and (ReqTo = 'Production'
             or ReqTo ='Product Request Sheet'
             or ReqTo ='Product Review Sheet'
             or ReqTo ='Product Review and Request')
             and isnull(H.DocNo,'') <> ''
             then

             isnull((select case when isnull(count(id),0)=0 then 'Complete' else 'Process' end
                    from tb_Productionlist P
                    where P.[Status] ='Process' and H.ReqNo = P.ReqNo)
             ,H.[Status])
        else
           H.[Status]
        end as [Status]
 ,H.[CreateDate]
 ,H.[CreateBy]
 ,H.[AcceptDate]
 ,H.[AcceptBy]
 ,H.[RefReviewSheet]
 ,H.[TargetCost]
 ,H.[RefPODate]
 ,D.[Remain]
 ,H.[DWGAtt]
 ,H.[Urgent]
 ,H.[Inspection]
 ,H.[CMM]
 ,H.[RemarkIns]
 ,H.[OrderFlag]
 ,H.[AcceptFlag]
 ,H.[DocNo]
 ,H.[SWNo]
 ,D.[id]
 ,D.[ReqNo]
 ,D.[Weight]
 ,D.[Material]
 ,D.[Remark]
 ,D.[SS]
 ,D.[ProductType]
 ,D.[LevelNo]
 ,D.[Partial]
 ,D.[ShipNo]
 ,D.[OrderQty]
 ,D.[OrderNo]
 ,D.ID as DetailID
 ,D.StockQty as Stock
 ,isnull((select QuotationMaker from tb_Tools T where T.CodeNo = D.CodeNo),'') as QuoMaker
FROM tb_ProductRequestHD H JOIN tb_ProductRequestDT D ON H.ReqNo=D.ReqNo
left join tb_Contact C on C.ContactNo = left(H.CSTMNo,LEN(C.ContactNo))
where         D.SS <>0
 and (@CSTMNo is null or CSTMNo like '%'+@CSTMNo+'%')
 and (@CSTMName is null or C.NameEng like '%'+@CSTMName +'%')
 and (@PartNo is null or D.PartNo like '%'+@PartNo +'%')
 and (@PartName is null or D.PartName like '%'+@PartName +'%')
 and (@Model is null or D.Model like '%'+@Model+'%')
and (@PRNo is null or H.ReqNo  like '%'+@PRNo+'%')
and (@CreateBy is null or H.CreateBy = @CreateBy)
and (@RefPONo is null or H.RefPONo like '%'+@RefPONo+'%')

and (@chkDelivery =0 or (@chkDelivery =1 and convert(nvarchar(15),DeliveryTime,112) =convert(nvarchar(15),@DeliveryTime,112)))
 and (@Status is null or convert(nvarchar(10),H.[Status]) =@Status)
 and convert(varchar(20),H.CreateDate,112) between convert(varchar(20), @dtStart,112) and convert(varchar(20), @dtEnd,112)

order by H.ReqNo,D.[No]

OPTION (RECOMPILE)
-------------------------------
https://www2.thaiadmin.org/board/index.php?topic=129843.0;imode
```
