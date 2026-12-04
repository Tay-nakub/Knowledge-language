# คลังโค้ด Visual Studio

รวมเทคนิคการเขียนโค้ด C# WinForms, Telerik และ SQL Server จำนวน **228 เรื่อง** แยกเป็นไฟล์ Markdown 1 เรื่องต่อ 1 ไฟล์ แปลงมาจากไฟล์ Word ต้นฉบับ (286 หัวข้อ รวมหัวข้อที่ซ้ำแล้วเหลือ 228)

เว็บไซต์: **https://tay-nakub.github.io/knowledge-language/** (ทุกคนเปิดดูได้ ส่วนการแก้ไขทำได้เฉพาะผู้ที่มีสิทธิ์เขียน repo นี้)

## โครงสร้าง

```
docs/<หมวด>/<เลข>-<ชื่อ>.md   เนื้อหาแต่ละเรื่อง (docs/_template.md คือไฟล์ต้นแบบ)
images/                     รูปประกอบ
synonyms.json               กลุ่มคำเหมือนสำหรับการค้นหา
categories.json             ชื่อหมวด
site/index.html             หน้าเว็บค้นหา
scripts/build_data.py       สร้าง site/data.json จาก docs/
.github/workflows/pages.yml สร้างและเผยแพร่เว็บอัตโนมัติทุกครั้งที่แก้ไข
```

## รูปแบบไฟล์แต่ละเรื่อง

```markdown
---
title: "ชื่อเรื่อง"
category: gridview
tags: ["color", "ViewCellFormatting"]
aliases: ["dgv", "datagridview"]   # คำเหมือน ใช้ตอนค้นหา
languages: ["csharp"]
source_rows: ["2.28"]               # ตาราง.แถว ในไฟล์ Word ต้นฉบับ
---
# ชื่อเรื่อง
คำอธิบาย + โค้ด + รูป
```

## สำหรับผู้ดูแล: เพิ่ม ลบ แก้ไข

ที่ท้ายหน้าเว็บกด **"สำหรับผู้ดูแล"** จะมีปุ่มต่อไปนี้ (ปุ่มจะพาไปหน้าแก้ไขบน GitHub ต้องล็อกอินบัญชีที่มีสิทธิ์เขียน repo)

- **+ เพิ่มเรื่องใหม่**: เปิดไฟล์ใหม่พร้อมแบบฟอร์มและเลขลำดับถัดไปให้ แก้ชื่อไฟล์และเนื้อหา แล้วกด Commit
- **แก้ไขเรื่องนี้ / ลบเรื่องนี้**: อยู่ในหน้ารายละเอียดของแต่ละเรื่อง
- **อัปโหลดรูป**: อัปโหลดเข้าโฟลเดอร์ `images/` แล้วอ้างในไฟล์ด้วย `![คำอธิบาย](../../images/ชื่อรูป.png)`
- **แก้คำเหมือน / แก้ชื่อหมวด**: แก้ `synonyms.json` และ `categories.json`

หลัง Commit ระบบจะสร้างเว็บใหม่เองภายใน 1–2 นาที ดูสถานะได้ที่แท็บ **Actions** ถ้าไฟล์ไหนมีปัญหา (เช่นเลขซ้ำ หรืออ้างรูปที่ไม่มี) จะมีคำเตือนในขั้นตอน "สร้าง data.json"

กฎสั้นๆ: ชื่อไฟล์ต้องขึ้นต้นด้วยเลขที่ไม่ซ้ำกัน, `category` ต้องตรงกับชื่อโฟลเดอร์ใน `categories.json` (ถ้าเป็นหมวดใหม่ ให้เพิ่มใน `categories.json` ด้วย), ส่วน `tags` และ `aliases` ใส่หรือไม่ใส่ก็ได้

## เปิดเว็บในเครื่องตัวเอง

```
python scripts/build_data.py
cd site
python -m http.server 8000
# แล้วเปิด http://localhost:8000
```

## ข้อมูลที่ถูกปิดไว้

ก่อนแปลง ได้แทนที่ข้อมูลที่ไม่ควรเผยแพร่ด้วยค่าตัวอย่าง:

- User ID ใน connection string: 2 จุด
- ชื่อฐานข้อมูลบริษัท: 83 จุด
- ชื่อบุคคล: 5 จุด
- SetConnection ที่ใส่ user/pass ตรงๆ: 1 จุด
- IP address: 12 จุด
- ชื่อบริษัท/ลูกค้า: 68 จุด
- ชื่อเครื่อง/server ใน UNC path: 13 จุด
- ชื่อผู้ใช้ใน path: 10 จุด
- รหัสผ่านใน ALTER LOGIN: 1 จุด
- DBLogin / DBPass ที่ใส่ค่าตรงๆ: 2 จุด
- อีเมล: 4 จุด

ค่าที่ใช้แทน เช่น `YOUR_SERVER`, `YOUR_USER`, `***`, `DB_xxx`, `user@example.com`, `\\FILESERVER\` เวลานำโค้ดไปใช้ให้เปลี่ยนเป็นค่าจริงของโปรเจกต์ ก่อนเพิ่มเรื่องใหม่ ให้ตรวจว่าไม่มีรหัสผ่าน IP หรือข้อมูลลูกค้าติดมาด้วย เพราะ repo และเว็บนี้เปิดสาธารณะ

## สารบัญ

### การเชื่อมต่อฐานข้อมูลและการตั้งค่า (6)

- [Connection String ควรเขียนไว้ใน Class กลาง](docs/connection/000-connection-string-class.md)
- [ประกาศ DataContext ไว้ส่วนหัวของหน้าโปรแกรม](docs/connection/001-datacontext.md)
- [ประกาศ DataContext แบบ static เมื่อเรียกจาก static method](docs/connection/038-datacontext-static-static-method.md)
- [รัน SQL จาก C# แบบไม่ Time out (SqlCommand)](docs/connection/226-sql-csharp-time-out-sqlcommand.md)
- [บันทึกการตั้งค่าเป็นไฟล์ XML](docs/connection/243-xml.md)
- [เรียก DataClass โดยอ่านค่าจาก Web.config / Settings](docs/connection/282-dataclass-web-config-settings.md)

### SQL Server — คำสั่ง Query (33)

- [ย้ายข้อมูลจากตารางหนึ่งไปอีกตาราง (INSERT INTO ... SELECT)](docs/sql/003-insert-into-select.md)
- [ลบข้อมูลในตาราง (DELETE)](docs/sql/004-delete.md)
- [ลบข้อมูลทั้งตารางและรีเซ็ต ID ให้เริ่มที่ 1 (TRUNCATE)](docs/sql/005-id-truncate.md)
- [แสดงเลขลำดับแถวใน SELECT (ROW_NUMBER)](docs/sql/023-select-row-number.md)
- [ใช้ IN และ NOT IN ใน SQL](docs/sql/030-in-not-in-sql.md)
- [SELECT ซ้อน SELECT (Subquery)](docs/sql/039-select-select-subquery.md)
- [LIKE และ NOT LIKE ใน SQL](docs/sql/052-like-not-like-sql.md)
- [SELECT แล้วเก็บค่าลงตัวแปร](docs/sql/054-select.md)
- [วนลูปใน SQL ด้วย CURSOR / FETCH](docs/sql/061-sql-cursor-fetch.md)
- [UPDATE ข้อมูลจากอีกตารางหนึ่ง](docs/sql/074-update.md)
- [เรียก Stored Procedure (EXEC)](docs/sql/088-stored-procedure-exec.md)
- [สร้าง Function ใน SQL](docs/sql/092-function-sql.md)
- [หาข้อมูลซ้ำด้วย GROUP BY + HAVING COUNT > 1](docs/sql/093-group-by-having-count.md)
- [วนลูป WHILE เพื่อ Set ID](docs/sql/097-while-set-id.md)
- [ป้องกันการ Insert ข้อมูลพร้อมกัน](docs/sql/106-insert.md)
- [รันเลขลำดับที่ใน SQL (มีตัวแปร / ไม่มีตัวแปร)](docs/sql/118-sql.md)
- [GROUP BY ตามเดือน](docs/sql/126-group-by.md)
- [Set ID ให้รันตามลำดับ](docs/sql/136-set-id.md)
- [ตัวอย่าง SQL (รูป)](docs/sql/137-sql.md)
- [ตัวอย่าง Query เงินเดือน (JOIN หลายตาราง)](docs/sql/138-query-join.md)
- [TRY / CATCH ใน SQL Server](docs/sql/164-try-catch-sql-server.md)
- [INSERT แล้วดึง ID ใหม่กลับมา (OUTPUT / SCOPE_IDENTITY)](docs/sql/166-insert-id-output-scope-identity.md)
- [Collation Thai_CI_AI (เทียบข้อความไทย)](docs/sql/168-collation-thai-ci-ai.md)
- [ตัวแปรตาราง (Table Variable) ใน SQL](docs/sql/174-table-variable-sql.md)
- [SUM / COUNT / DISTINCT ใน SQL](docs/sql/186-sum-count-distinct-sql.md)
- [เพิ่มคอลัมน์ใหม่ (ALTER TABLE ADD)](docs/sql/187-alter-table-add.md)
- [GROUP BY และ ORDER BY DESC (Top N)](docs/sql/188-group-by-order-by-desc.md)
- [SQL แปลง String เป็นรูปภาพ](docs/sql/195-sql-string.md)
- [SQL ลบข้อมูลทั้งตารางตามชื่อตาราง](docs/sql/212-sql.md)
- [ROLLBACK Transaction ใน SQL](docs/sql/248-rollback-transaction-sql.md)
- [SUM ใน SQL](docs/sql/263-sum-sql.md)
- [รวมหลายแถวเป็นข้อความเดียว (COALESCE)](docs/sql/271-coalesce.md)
- [SQL PIVOT แปลงแถวเป็นคอลัมน์](docs/sql/280-sql-pivot.md)

### SQL Server — ดูแลและค้นหาในฐานข้อมูล (22)

- [หา Stored / Table / Function ที่แก้ไขล่าสุด](docs/sql-admin/128-stored-table-function.md)
- [ดูจำนวนตาราง จำนวนแถว และขนาดของแต่ละตาราง](docs/sql-admin/130-topic.md)
- [ดูคอลัมน์ ชนิดข้อมูล และ Primary Key ของตาราง](docs/sql-admin/131-primary-key.md)
- [หาตารางที่มี ID แบบ Auto (Identity)](docs/sql-admin/133-id-auto-identity.md)
- [เปรียบเทียบ Stored ระหว่าง 2 ฐานข้อมูล (Compare Stored)](docs/sql-admin/144-stored-compare-stored.md)
- [ค้นหาคำใน Stored / Function ทุกฐานข้อมูล](docs/sql-admin/176-stored-function.md)
- [หาว่าค่านี้อยู่ในตารางไหนบ้าง (Find data)](docs/sql-admin/177-find-data.md)
- [ทำให้ Query เร็วขึ้นด้วย OPTION (RECOMPILE)](docs/sql-admin/181-query-option-recompile.md)
- [รีเซ็ตรหัสผ่าน sa ใน SQL Server](docs/sql-admin/201-sa-sql-server.md)
- [สั่ง Start SQL Job](docs/sql-admin/205-start-sql-job.md)
- [ดูว่า SQL ใช้ User และเครื่องอะไร](docs/sql-admin/208-sql-user.md)
- [ค้นหาชื่อตารางใน SQL](docs/sql-admin/213-sql.md)
- [Shrink Log ลดขนาดไฟล์ Log](docs/sql-admin/222-shrink-log-log.md)
- [ดู Recovery Model ของฐานข้อมูล](docs/sql-admin/223-recovery-model.md)
- [ดูประวัติ Query ที่รันใน SQL Server](docs/sql-admin/249-query-sql-server.md)
- [Script Restore หลายฐานข้อมูล](docs/sql-admin/251-script-restore.md)
- [Script Backup หลายฐานข้อมูล / หลายไฟล์](docs/sql-admin/252-script-backup.md)
- [หาตารางที่มีชื่อคอลัมน์เหมือนกัน](docs/sql-admin/258-topic.md)
- [ตรวจ SQL Server ทำงานช้า: ใครรันอยู่ / Query ไหนช้า](docs/sql-admin/259-sql-server-query.md)
- [Kill Process ที่ค้างใน SQL Server](docs/sql-admin/261-kill-process-sql-server.md)
- [ดูชื่อและขนาดของฐานข้อมูล](docs/sql-admin/269-topic.md)
- [ส่งอีเมลผ่าน SQL Server (Database Mail)](docs/sql-admin/278-sql-server-database-mail.md)

### GridView / DataGridView (48)

- [DataGridView แก้ไขข้อมูลแล้วเข้า CellEndEdit](docs/gridview/008-datagridview-cellendedit.md)
- [สร้างรายการ ComboBox ใน DataGridView](docs/gridview/013-combobox-datagridview.md)
- [DataGridView / OleDb พื้นฐาน (VB.NET)](docs/gridview/016-datagridview-oledb-vb-net.md)
- [ส่งข้อมูลทั้งแถวกลับไปหน้าที่เรียก (GridViewRowInfo)](docs/gridview/017-gridviewrowinfo.md)
- [ซ่อนข้อความ Operator ในช่อง Filter ของ GridView](docs/gridview/019-operator-filter-gridview.md)
- [เพิ่มข้อมูลแบบกำหนดค่าตายตัวใน ComboBoxColumn](docs/gridview/025-comboboxcolumn.md)
- [หาแถวและค่าคอลัมน์ปัจจุบันใน GridView (CurrentRow)](docs/gridview/026-gridview-currentrow.md)
- [ซ่อนคอลัมน์ GridView (IsVisible)](docs/gridview/031-gridview-isvisible.md)
- [เทคนิค Search ใน GridView ควรใช้คู่กับ Filter](docs/gridview/035-search-gridview-filter.md)
- [รูปแบบวันที่ในคอลัมน์ DateTime ของ GridView](docs/gridview/037-datetime-gridview.md)
- [FilterDescriptor กรองข้อมูล GridView จาก TextBox](docs/gridview/041-filterdescriptor-gridview-textbox.md)
- [ใส่รายการเข้า ComboBox ที่อยู่ใน GridView](docs/gridview/049-combobox-gridview.md)
- [ตรวจค่าที่กรอกผิดใน GridView (ValueChanging, e.Cancel)](docs/gridview/050-gridview-valuechanging-e-cancel.md)
- [GridView แบบ MultiComboBox รับค่าจากฐานข้อมูล](docs/gridview/051-gridview-multicombobox.md)
- [ล็อกคอลัมน์ให้อยู่กับที่ (IsPinned)](docs/gridview/053-ispinned.md)
- [วนอ่านข้อมูลทีละแถวจาก GridView](docs/gridview/055-gridview.md)
- [ให้แถว Add New อยู่ด้านล่าง GridView](docs/gridview/056-add-new-gridview.md)
- [ใส่เลขลำดับบรรทัดใน GridView](docs/gridview/059-gridview.md)
- [ผูก Event ของ GridView ด้วยโค้ด (+=)](docs/gridview/060-event-gridview.md)
- [ใช้ ContextMenu ของเราเองแทนของ GridView](docs/gridview/062-contextmenu-gridview.md)
- [ปิดปุ่ม Delete ใน GridView](docs/gridview/064-delete-gridview.md)
- [ลบแถวใน GridView (แถวปัจจุบัน / หลายแถว)](docs/gridview/066-gridview.md)
- [ล้าง Filter ของ GridView](docs/gridview/067-filter-gridview.md)
- [เปรียบเทียบวันที่ใน GridView](docs/gridview/071-gridview.md)
- [ใส่สีแถว / เซลล์ใน GridView](docs/gridview/072-gridview.md)
- [DropDownList ใน GridView](docs/gridview/076-dropdownlist-gridview.md)
- [แสดงทศนิยม 2 ตำแหน่งใน GridView (FormatString {0:N2})](docs/gridview/078-gridview-formatstring-n2.md)
- [GridView: แถวใหม่มี RowIndex -1 ต้อง return ก่อน](docs/gridview/084-gridview-rowindex-return.md)
- [ส่งหลายแถวของ GridView ข้ามหน้าด้วย List](docs/gridview/086-gridview-list.md)
- [Hierarchical Grid (ตารางแม่-ลูก) และปุ่ม Expand/Collapse ทั้งหมด](docs/gridview/101-hierarchical-grid-expand-collapse.md)
- [จัดกลุ่มหัวคอลัมน์ (ColumnGroupsViewDefinition)](docs/gridview/105-columngroupsviewdefinition.md)
- [BrowseColumn ใน GridView ตั้งค่า OpenFileDialog](docs/gridview/112-browsecolumn-gridview-openfiledialog.md)
- [ปรับความกว้างคอลัมน์ตามข้อความ (BestFitColumns)](docs/gridview/113-bestfitcolumns.md)
- [จัดกลุ่มข้อมูลใน GridView (Grouping)](docs/gridview/140-gridview-grouping.md)
- [วน ChildRows เอาเฉพาะแถวที่แสดงอยู่](docs/gridview/145-childrows.md)
- [Checkbox เลือกทั้งหมด (Select All)](docs/gridview/147-checkbox-select-all.md)
- [กด Tab แล้วเพิ่มแถวใหม่ใน GridView](docs/gridview/154-tab-gridview.md)
- [GridViewComboBoxColumn พิมพ์ค่าใหม่ได้ถ้าไม่มีในรายการ](docs/gridview/158-gridviewcomboboxcolumn.md)
- [ขยับแถวขึ้น/ลงใน GridView](docs/gridview/159-gridview.md)
- [GridViewComboBoxColumn กับ Filter](docs/gridview/199-gridviewcomboboxcolumn-filter.md)
- [ล็อกคอลัมน์และแถวให้อยู่กับที่ (Pinned)](docs/gridview/207-pinned.md)
- [ToolTipText ใน GridView](docs/gridview/220-tooltiptext-gridview.md)
- [ปรับความสูงแถวและหัวคอลัมน์ใน GridView](docs/gridview/245-gridview.md)
- [Function เพิ่มแถวลง GridView](docs/gridview/255-function-gridview.md)
- [แบ่งหน้า GridView (Paging)](docs/gridview/265-gridview-paging.md)
- [Checkbox ใน GridView: ใส่สีและขยายขนาด](docs/gridview/266-checkbox-gridview.md)
- [ผลรวมใน GridView (Summary Row / Group Sum)](docs/gridview/273-gridview-summary-row-group-sum.md)
- [GridView กำหนดค่าสูงสุดของคอลัมน์ตัวเลข](docs/gridview/275-gridview.md)

### ComboBox / MultiColumnComboBox / DropDown (11)

- [MultiColumnComboBox ดึงข้อมูลจาก Stored Procedure มาแสดง](docs/combobox/002-multicolumncombobox-stored-procedure.md)
- [ComboBox ไม่เลือกค่าเริ่มต้น (SelectedIndex = -1)](docs/combobox/014-combobox-selectedindex.md)
- [ผูก DataTable เข้า ComboBox](docs/combobox/048-datatable-combobox.md)
- [MultiColumnComboBoxElement แบบหลายคอลัมน์ (นอก GridView)](docs/combobox/080-multicolumncomboboxelement-gridview.md)
- [MultiColumnComboBox เลือกคอลัมน์ที่จะแสดง](docs/combobox/095-multicolumncombobox.md)
- [MultiColumnComboBox ค้นหาในตัวเอง (AutoFilter / AutoComplete)](docs/combobox/099-multicolumncombobox-autofilter-autocomplete.md)
- [MultiColumnComboBox ซ่อนบางคอลัมน์](docs/combobox/152-multicolumncombobox.md)
- [GridViewMultiComboBoxColumn ให้ Filter ตัวเอง](docs/combobox/198-gridviewmulticomboboxcolumn-filter.md)
- [ดึงค่าจาก RadMultiColumnComboBoxElement ใน GridView](docs/combobox/200-radmulticolumncomboboxelement-gridview.md)
- [เพิ่ม Font ลง DropDown](docs/combobox/210-font-dropdown.md)
- [RadDropDownList ปิดการเลื่อนด้วยลูกกลิ้งเมาส์](docs/combobox/277-raddropdownlist.md)

### Form และ Controls (28)

- [คลิกขวาแล้วแสดงเมนู ใช้ ContextMenuStrip](docs/ui/009-contextmenustrip.md)
- [ปิด/ซ่อนหน้าปัจจุบันเมื่อไปหน้าอื่น (Hide / Close)](docs/ui/010-hide-close.md)
- [ให้ Form เปิดขึ้นมาอยู่กลางจอ (StartPosition)](docs/ui/011-form-startposition.md)
- [ส่งตัวแปร RadTextBox ข้ามหน้า (Telerik)](docs/ui/015-radtextbox-telerik.md)
- [ปิดการใช้งาน Control (Enabled = false)](docs/ui/024-control-enabled-false.md)
- [RadPageView: เลือกหน้า ลำดับหน้า และซ่อนหน้า](docs/ui/027-radpageview.md)
- [เอาแถบหัว Form ออก (FormBorderStyle)](docs/ui/033-form-formborderstyle.md)
- [KeyDown: รับเฉพาะตัวเลข](docs/ui/034-keydown.md)
- [BrowseEditor ใส่ค่าที่เลือก](docs/ui/045-browseeditor.md)
- [ตรวจการกด Enter (KeyChar == 13)](docs/ui/047-enter-keychar.md)
- [เปลี่ยน Cursor เป็นรอโหลดขณะทำงาน](docs/ui/085-cursor.md)
- [ProgressBar แสดงความคืบหน้า](docs/ui/089-progressbar.md)
- [Control หายจากหน้า Design จะเอากลับมาอย่างไร](docs/ui/090-control-design.md)
- [MessageBox แบบต่างๆ (ยืนยัน Yes/No)](docs/ui/096-messagebox-yes-no.md)
- [RadTextBox กด Enter ไม่ได้ ให้ตั้ง AcceptsReturn](docs/ui/104-radtextbox-enter-acceptsreturn.md)
- [ตัวอักษรวิ่งบน Form](docs/ui/115-form.md)
- [ย้ายตำแหน่งปุ่มใน RadStatusStrip](docs/ui/116-radstatusstrip.md)
- [ให้ CollapsiblePanel เปิดไว้](docs/ui/122-collapsiblepanel.md)
- [ส่งค่า RadTextBox ไปอีกหน้า](docs/ui/123-radtextbox.md)
- [สีตัวอักษร (Font color)](docs/ui/127-font-color.md)
- [ทำเส้นคั่นด้วย Label](docs/ui/149-label.md)
- [คลิก/กด Tab เปลี่ยนหน้า](docs/ui/157-tab.md)
- [เปิด Form ที่เปิดอยู่แล้วให้ Show ของเดิม](docs/ui/171-form-show.md)
- [กรองข้อมูลจาก TextBox (TextChanged)](docs/ui/204-textbox-textchanged.md)
- [ปุ่ม Telerik และใส่รูปในปุ่ม](docs/ui/209-telerik.md)
- [กล่องรับข้อความเหตุผล (InputBox)](docs/ui/229-inputbox.md)
- [RadSplitContainer: ปรับขนาดและซ่อน Panel](docs/ui/274-radsplitcontainer-panel.md)
- [Popup แจ้งเตือนตอนล็อกอิน (NotifyIcon)](docs/ui/285-popup-notifyicon.md)

### วันที่และเวลา (13)

- [แปลงรูปแบบวันที่ (ParseExact / String.Format)](docs/datetime/012-parseexact-string-format.md)
- [DateTime ที่เป็น null (Nullable / ตรวจค่าว่าง)](docs/datetime/040-datetime-null-nullable.md)
- [เอาเฉพาะวันเดือนปีใน SQL (ตัดเวลา)](docs/datetime/065-sql.md)
- [เปรียบเทียบวันที่ใน C#](docs/datetime/070-csharp.md)
- [DateTimePicker และ Extension Method](docs/datetime/121-datetimepicker-extension-method.md)
- [หาวันที่ที่น้อยกว่าวันที่กำหนด (DATEADD)](docs/datetime/125-dateadd.md)
- [แปลง varchar เป็น int เพื่อเทียบวันที่ (CAST)](docs/datetime/146-varchar-int-cast.md)
- [Function ข้ามวันหยุด / หาวันส่งของจริง](docs/datetime/161-function.md)
- [เปรียบเทียบวันที่ใน SQL](docs/datetime/170-sql.md)
- [Convert ไม่ได้ให้เป็น null (ISDATE)](docs/datetime/179-convert-null-isdate.md)
- [SQL ตรวจวันหยุดเสาร์-อาทิตย์ วันแรก/วันสุดท้ายของเดือน](docs/datetime/228-sql.md)
- [แปลงเวลา (Time / TimeSpan) ใน SQL และ C#](docs/datetime/239-time-timespan-sql-csharp.md)
- [อ่านค่า DateTime จาก Excel เข้า C#](docs/datetime/244-datetime-excel-csharp.md)

### ข้อความและตัวเลข (8)

- [เติมเลข 0 ข้างหน้าให้ครบ 3 หลัก (001)](docs/string/028-topic.md)
- [ตัดข้อความใน SQL (LEFT / SUBSTRING / STRING_SPLIT)](docs/string/029-sql-left-substring-string-split.md)
- [ตัดข้อความใน C# (Substring / Split / Left)](docs/string/057-csharp-substring-split-left.md)
- [ดัก null ให้คืนค่าว่าง](docs/string/058-null.md)
- [REPLACE ใน SQL](docs/string/114-replace-sql.md)
- [แปลงตัวอักษรเป็นตัวพิมพ์ใหญ่ (UPPER)](docs/string/124-upper.md)
- [สุ่มตัวเลข Random (SQL และ C#)](docs/string/155-random-sql-csharp.md)
- [ใส่ลูกน้ำตัวเลข ToString("###,###.00")](docs/string/264-tostring.md)

### DataTable / List / LINQ (12)

- [DataTable: Order by และวนลูป Foreach](docs/data/042-datatable-order-by-foreach.md)
- [LINQ กับ foreach ให้ผลเหมือนกัน](docs/data/087-linq-foreach.md)
- [สร้าง DataTable](docs/data/091-datatable.md)
- [แปลง List จาก SQL เป็น DataTable (LINQToDataTable)](docs/data/103-list-sql-datatable-linqtodatatable.md)
- [Order by ด้วย LINQ](docs/data/139-order-by-linq.md)
- [LINQ เลือกข้อมูลแบบมีเงื่อนไข (.Select)](docs/data/197-linq-select.md)
- [ลบรายการใน DataTable ด้วย List](docs/data/211-datatable-list.md)
- [List และ Distinct](docs/data/219-list-distinct.md)
- [List of object](docs/data/231-list-of-object.md)
- [C# คืนค่ามากกว่า 1 ค่า (out / Tuple)](docs/data/254-csharp-out-tuple.md)
- [IDictionary](docs/data/256-idictionary.md)
- [จัดกลุ่มข้อมูลใน DataTable (Group)](docs/data/268-datatable-group.md)

### ไฟล์และโฟลเดอร์ (11)

- [เลือกโฟลเดอร์ด้วย FolderBrowserDialog](docs/file/036-folderbrowserdialog.md)
- [เปลี่ยนชื่อไฟล์รูปก่อนบันทึก](docs/file/043-topic.md)
- [คัดลอกไฟล์ (File.Copy) และตรวจโฟลเดอร์](docs/file/109-file-copy.md)
- [เปิดไฟล์ด้วยโปรแกรมของ Windows (Process.Start)](docs/file/110-windows-process-start.md)
- [เลือกไฟล์และจำกัดขนาดไฟล์ (OpenFileDialog)](docs/file/111-openfiledialog.md)
- [เปลี่ยนชื่อไฟล์ (File.Move)](docs/file/180-file-move.md)
- [เปิดไฟล์ผ่าน Stream](docs/file/183-stream.md)
- [ลบไฟล์ (File.Delete)](docs/file/193-file-delete.md)
- [หา Path Desktop และสร้างโฟลเดอร์](docs/file/194-path-desktop.md)
- [Open File Stream](docs/file/202-open-file-stream.md)
- [Import ไฟล์ CSV](docs/file/225-import-csv.md)

### Excel / PDF / Export (15)

- [Export GridView เป็น Excel](docs/excel-pdf/063-export-gridview-excel.md)
- [Export Excel ให้ตัวเลขเป็นรูปแบบปกติ (ExcelExportType)](docs/excel-pdf/079-export-excel-excelexporttype.md)
- [Export GridView เป็น PDF](docs/excel-pdf/148-export-gridview-pdf.md)
- [Export Excel จาก Windows Form](docs/excel-pdf/151-export-excel-windows-form.md)
- [เปิด PDF ในโปรแกรมด้วย RadPdfViewer](docs/excel-pdf/165-pdf-radpdfviewer.md)
- [PDF เบื้องต้น](docs/excel-pdf/182-pdf.md)
- [รวมไฟล์ PDF เป็นไฟล์เดียว](docs/excel-pdf/184-pdf.md)
- [ใส่ลายน้ำ (Watermark) ใน PDF](docs/excel-pdf/185-watermark-pdf.md)
- [Export Excel ด้วย EPPlus](docs/excel-pdf/227-export-excel-epplus.md)
- [ใส่รูปภาพลง Excel ด้วย C#](docs/excel-pdf/230-excel-csharp.md)
- [Import ไฟล์ Excel ด้วย EPPlus](docs/excel-pdf/232-import-excel-epplus.md)
- [แปลง Excel เป็น PDF](docs/excel-pdf/235-excel-pdf.md)
- [แปลง Word (Docx/Doc) เป็น PDF](docs/excel-pdf/238-word-docx-doc-pdf.md)
- [Export ข้อมูลเป็น Excel โดยไม่ต้องมีไฟล์ต้นแบบ](docs/excel-pdf/247-export-excel.md)
- [แปลง PDF เป็น Excel (Spire.PDF)](docs/excel-pdf/281-pdf-excel-spire-pdf.md)

### Report / Crystal Reports / การพิมพ์ (12)

- [เรียกใช้ Report จาก Class Report กลาง](docs/report/007-report-class-report.md)
- [พิมพ์ GridView: ตั้งค่าการพิมพ์และ Print Preview](docs/report/020-gridview-print-preview.md)
- [แต่งสีตารางตอนพิมพ์ (PrintCellFormatting)](docs/report/022-printcellformatting.md)
- [Report จาก DataTable + Stored ไม่ต้องสร้าง Table](docs/report/142-report-datatable-stored-table.md)
- [Crystal Reports ตรวจหน้าสุดท้าย](docs/report/175-crystal-reports.md)
- [แก้ Error: Could not load file or assembly (Crystal Reports)](docs/report/190-error-could-not-load-file.md)
- [SQL แปลง Base64 เป็นรูปสำหรับ Crystal Reports](docs/report/196-sql-base64-crystal-reports.md)
- [สร้าง QR Code](docs/report/203-qr-code.md)
- [แก้ Font / Region ญี่ปุ่นให้พิมพ์ Report ได้](docs/report/221-font-region-report.md)
- [Font ภาษาไทยใน Report / Export PDF แล้วตัวอักษรหาย](docs/report/233-font-report-export-pdf.md)
- [Crystal Reports กำหนดจำนวนทศนิยมแบบ Dynamic](docs/report/234-crystal-reports-dynamic.md)
- [แปลงไฟล์ RPT เป็น PDF](docs/report/242-rpt-pdf.md)

### ระบบ เครื่องมือ และอื่นๆ (9)

- [try / catch / finally](docs/system/018-try-catch-finally.md)
- [ปิด Process ของ Excel ที่ค้าง](docs/system/120-process-excel.md)
- [ดึงรายการโปรแกรมที่ติดตั้งในเครื่อง](docs/system/134-topic.md)
- [เพิ่ม Project อื่นเข้า Solution (Existing Project)](docs/system/141-project-solution-existing-project.md)
- [ยุบ/ขยายโค้ดใน Visual Studio (Ctrl+M+O / Ctrl+M+P)](docs/system/153-visual-studio-ctrl-m-o.md)
- [ตั้งค่า Service ให้ Start อัตโนมัติเมื่อ Restart Server](docs/system/191-service-start-restart-server.md)
- [ซ่อนโค้ดด้วย #region](docs/system/241-region.md)
- [ส่งข้อความ Line Notify](docs/system/257-line-notify.md)
- [ส่งข้อมูลไป PDA ผ่าน FTP](docs/system/279-pda-ftp.md)
