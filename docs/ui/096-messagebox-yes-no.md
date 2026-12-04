---
title: "MessageBox แบบต่างๆ (ยืนยัน Yes/No)"
category: ui
tags: ["MessageBox", "confirm"]
aliases: ["ข้อความแจ้งเตือน", "popup", "แจ้งเตือน"]
languages: ["csharp"]
source_rows: ["2.53", "2.68"]
---

# MessageBox แบบต่างๆ (ยืนยัน Yes/No)

> รวมจาก 2 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## MessageBox

```csharp
MessageBox.Show("ไม่สามารถทำรายการได้ กรุณาทำการบันทึก Type ก่อนทำรายการบันทึก Brand \n หมายเหตุ* การทำรายการบันทึก Type จะทำให้ข้อมูลในรายการ Brand นั้นหายไป กรุณาเก็บข้อมูลดังกล่าวไว้ที่ยังไฟล์อื่นก่อนครับ", "Error", MessageBoxButtons.OK,MessageBoxIcon.Error);
```

## messageBox ต่างๆ

```csharp
if (MessageBox.Show("คุณต้องการที่จะทำการอัพเดตการคืนอุปกรณ์ ใช่หรือไม่??", "อัพเดตการคืนอุปกรณ์", MessageBoxButtons.YesNo, MessageBoxIcon.Question) == DialogResult.Yes)
```
