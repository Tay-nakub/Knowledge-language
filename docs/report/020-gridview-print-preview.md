---
title: "พิมพ์ GridView: ตั้งค่าการพิมพ์และ Print Preview"
category: report
tags: ["print", "PrintPreview", "gridview"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "report", "รายงาน", "crystal", "rpt", "ปริ้น"]
languages: ["csharp"]
source_rows: ["0.25", "0.26"]
---

# พิมพ์ GridView: ตั้งค่าการพิมพ์และ Print Preview

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## คำสั่งในการเช็คค่า Datagridview การปริ้นรายงาน

PrintGrouping - กำหนดว่าการจัดกลุ่มจะถูกพิมพ์
PrintSummaries - กำหนดว่าแถวสรุปจะถูกพิมพ์
PrintHiddenRows - กำหนดว่าแถวที่ซ่อนอยู่จะถูกพิมพ์
PrintHiddenColumns - กำหนดว่าคอลัมน์ที่ซ่อนอยู่จะถูกพิมพ์
PrintHeaderOnEachPage - กำหนดว่าเซลล์ส่วนหัวจะถูกพิมพ์ในแต่ละหน้า
FitWidthMode - กำหนดวิธี RadGridView จะถูกวางตำแหน่งบนหน้าเว็บ มีสามการตั้งค่าที่เป็นไปได้สำหรับคุณสมบัตินี้คือ:

PrintCellPaint
This event allow you to access the cell and to paint in it whatever you need. Here is a sample, where we will paint a green dot when the product quantity is more than 20 and a red dot if it is less:
PrintCellPaint
เหตุการณ์นี้จะช่วยให้คุณสามารถเข้าถึงเซลล์และการวาดในสิ่งที่คุณต้องการ นี่คือตัวอย่างที่เราจะทาสีจุดสีเขียวเมื่อปริมาณผลิตภัณฑ์ที่เป็นมากกว่า 20 และจุดสีแดงถ้าเป็นน้อย

Collapse imagePrintCellFormatting
Just like the other formatting events of RadGridView, this event allows you to format the appearance of the cells in the printed document. Here is a very simple example, which demonstrates how to customize the appearance of the header and the summary rows:
ยุบ imagePrintCellFormatting
เช่นเดียวกับเหตุการณ์ที่เกิดขึ้นการจัดรูปแบบอื่น ๆ ของ RadGridView เหตุการณ์นี้ช่วยให้คุณสามารถจัดรูปแบบลักษณะของเซลล์ในเอกสารที่พิมพ์ นี่เป็นตัวอย่างที่ง่ายมากซึ่งแสดงให้เห็นถึงวิธีการกำหนดลักษณะของส่วนหัวและแถวสรุป:

## คำสั่งการปริ้นพรีวิว และ ใส่ true เพื่อให้ ปริ้นได้เรย

```csharp
                     this.dvCutoff.PrintPreview();
this.dvCutoff.Print(true);
```
