---
title: "หาว่าค่านี้อยู่ในตารางไหนบ้าง (Find data)"
category: sql-admin
tags: ["find", "search", "guid"]
aliases: ["gridview", "grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "กริด", "filter", "ฟิวเตอร์", "กรอง", "ค้นหา"]
languages: ["sql"]
source_rows: ["3.20"]
---

# หาว่าค่านี้อยู่ในตารางไหนบ้าง (Find data)

ถ้าคุณต้องการค้นหาว่า ค่า 631122E5-EE45-F011-B858-B02628F0EB44 (ซึ่งดูเหมือนเป็น GUID หรือ Uniqueidentifier) นี้มีอยู่ใน Table ใดบ้าง ภายในฐานข้อมูล SQL Server ปัจจุบัน — สามารถทำได้โดยการสร้าง Dynamic SQL ที่วนผ่านทุก Table และ Column แล้วค้นหาค่านี้ครับ

```sql
----Valid GUID
--ใช้ UNIQUEIDENTIFIER

DECLARE @SearchValue UNIQUEIDENTIFIER = '631122E5-EE45-F011-B858-B02628F0EB44';
DECLARE @SQL NVARCHAR(MAX) = '';

-- ✅ ประกาศตัวแปรให้ครบ 3 ตัว
DECLARE @Schema NVARCHAR(128), @Table NVARCHAR(128), @Column NVARCHAR(128);

-- ✅ Cursor เลือก 3 field
DECLARE cur CURSOR FOR
SELECT
s.name AS SchemaName,
t.name AS TableName,
c.name AS ColumnName
FROM
sys.columns c
JOIN
sys.tables t ON c.object_id = t.object_id
JOIN
sys.schemas s ON t.schema_id = s.schema_id
WHERE
c.system_type_id = 36;  -- 36 = uniqueidentifier

OPEN cur;

-- ✅ ใช้ FETCH INTO ให้ตรงกัน
FETCH NEXT FROM cur INTO @Schema, @Table, @Column;

WHILE @@FETCH_STATUS = 0
BEGIN
SET @SQL += '
IF EXISTS (SELECT 1 FROM ' + QUOTENAME(@Schema) + '.' + QUOTENAME(@Table) +
' WHERE ' + QUOTENAME(@Column) + ' = ''' + CAST(@SearchValue AS NVARCHAR(36)) + ''')
PRINT ''' + @Schema + '.' + @Table + ' -> ' + @Column + ''';';

FETCH NEXT FROM cur INTO @Schema, @Table, @Column;
END

CLOSE cur;
DEALLOCATE cur;

-- ✅ Execute all dynamic SQL
EXEC sp_executesql @SQL;

-------------------
----ไม่ใช่ GUID ที่ valid
--ใช้ NVARCHAR

DECLARE @SearchValue NVARCHAR(100) = '6051ca7532cd8269f50c2193';
DECLARE @SQL NVARCHAR(MAX) = '';

DECLARE @Schema NVARCHAR(128), @Table NVARCHAR(128), @Column NVARCHAR(128);

DECLARE cur CURSOR FOR
SELECT
s.name AS SchemaName,
t.name AS TableName,
c.name AS ColumnName
FROM
sys.columns c
JOIN
sys.tables t ON c.object_id = t.object_id
JOIN
sys.schemas s ON t.schema_id = s.schema_id
WHERE
c.system_type_id IN (167, 231, 175, 239, 36);
-- varchar, nvarchar, char, nchar, uniqueidentifier

OPEN cur;
FETCH NEXT FROM cur INTO @Schema, @Table, @Column;

WHILE @@FETCH_STATUS = 0
BEGIN
-- ไม่ใช้ TRY_CAST, เปรียบเทียบตรง ๆ แทน
SET @SQL += '
IF EXISTS (
SELECT 1
FROM ' + QUOTENAME(@Schema) + '.' + QUOTENAME(@Table) + '
WHERE ' + QUOTENAME(@Column) + ' = ''' + @SearchValue + '''
)
PRINT ''' + @Schema + '.' + @Table + ' -> ' + @Column + ''';';

FETCH NEXT FROM cur INTO @Schema, @Table, @Column;
END

CLOSE cur;
DEALLOCATE cur;

-- ✅ Execute โดยตรง ไม่ใช้ parameter (เพราะ CONCAT ไปแล้ว)
EXEC (@SQL);
```
