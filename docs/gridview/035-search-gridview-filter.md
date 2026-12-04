---
title: "เทคนิค Search ใน GridView ควรใช้คู่กับ Filter"
category: gridview
tags: ["search", "filter"]
aliases: ["grid view", "datagridview", "dgv", "radgridview", "raddatagridview", "ตาราง", "กริด", "ฟิวเตอร์", "กรอง", "ค้นหา", "find"]
languages: []
source_rows: ["0.40"]
---

# เทคนิค Search ใน GridView ควรใช้คู่กับ Filter

Datagridview หากต้องการsearch เทคนิค การใช้ search ควรใช้คู่กับ filter(ฟิวเตอร์) คือมีปุ่มให้กรอกข้อมูล ด้านบนของ Datagridview แล้วเอาข้อความนั้นไปกรองใน Datagridview   โดยเริ่มแรกให้โหลดข้อมูลมาทั้งหมด แล้วทำการกรองจากข้อความดังกล่าวจะทำให้เราไม่ต้องไปโหลด database ใหม่ทุกครั้งที่เปลี่ยนการค้นหา
