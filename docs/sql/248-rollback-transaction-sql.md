---
title: "ROLLBACK Transaction ใน SQL"
category: sql
tags: ["transaction", "rollback"]
aliases: []
languages: ["sql"]
source_rows: ["3.94"]
---

# ROLLBACK Transaction ใน SQL

```sql
SET NOCOUNT ON;
SET XACT_ABORT ON;

DECLARE @Error_msg NVARCHAR(MAX) = '';
DECLARE @re INT = 0;

BEGIN TRY

BEGIN TRAN;

--------------------------------
-- SQL  --
-- การทำงาน --
--------------------------------

SET @re = 1; --สำเร็จ

COMMIT TRAN;

END TRY
BEGIN CATCH

IF @@TRANCOUNT > 0
    ROLLBACK TRAN;

SET @Error_msg =
    'ErrorNumber=' + CAST(ERROR_NUMBER() AS NVARCHAR(50))
    + ' | Message=' + ERROR_MESSAGE()
    + ' | Procedure=' + ISNULL(ERROR_PROCEDURE(), '-')
    + ' | Line=' + CAST(ERROR_LINE() AS NVARCHAR(50));

INSERT INTO dbo._ADM_ErrorLog
(
    ErrorSC,
    ErrorLog,
    CDate,
    Cby
)
VALUES
(
    'ชื่อSP',
    @Error_msg,
    GETDATE(),
    'SQL Server'
);

SET @re = 0;  --ไม่สำเร็จ

END CATCH

SELECT @re AS re;
```
