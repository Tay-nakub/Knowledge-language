---
title: "SUM ใน SQL"
category: sql
tags: ["sum"]
aliases: ["ผลรวม", "summary", "รวม"]
languages: []
source_rows: ["3.109"]
---

# SUM ใน SQL

SELECT a.id
, a.PRNo
, a.PRQty
, SUM(b.PRQty) AS total

FROM tb_CreatePR a INNER JOIN tb_CreatePR b
ON  a.id >= b.id
AND a.PRNo = b.PRNo
--and  PRNo = 'PR202109-0019'
where a.prno = 'PR202109-0019'
GROUP BY a.id, a.PRNo, a.PRQty
ORDER BY a.id

ตัวอย่าง
/* Dummy table */

create table testing1
(col1 int not null identity(1,1),
col2 varchar(5),
col3 int)

insert into testing1
values ('a', 10), ('a', 20), ('a', 30), ('b', 40), ('b', 50)

/* Running total example */

SELECT a.col1
           , a.col2
           , a.col3
           , SUM(b.col3) AS total

FROM testing1 a INNER JOIN testing1 b
     ON  a.col1 >= b.col1
     AND a.col2 = b.col2

GROUP BY a.col1, a.col2, a.col3
ORDER BY a.col1

/* Edit to include Output */
col1    col2    col3    total
1            a         10       10
2            a         20       30
3            a         30       60
4            b         40       40
5            b         50       90

![SUM ใน SQL](../../images/263-sum-sql-1.png)
