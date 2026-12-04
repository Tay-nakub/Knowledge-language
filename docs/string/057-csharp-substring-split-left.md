---
title: "ตัดข้อความใน C# (Substring / Split / Left)"
category: string
tags: ["substring", "split", "c#"]
aliases: ["ตัดสติง", "ตัดสตริง", "ตัดคำ", "string_split"]
languages: ["csharp"]
source_rows: ["2.11", "2.38", "3.16", "3.96"]
---

# ตัดข้อความใน C# (Substring / Split / Left)

> รวมจาก 4 หัวข้อที่ซ้ำหรือใกล้เคียงกันในไฟล์ต้นฉบับ

## ตัดสติง

```csharp
string text = "This is a book.";
string ans = text.Substring(5,4); = "is a"
5 คือตำแหน่ง ที่เราจะเริ่มตัดและเลือกตัด 4 ตัวอักษรติดกัน
string abc = text.Substring(0,3); = "Thi"
0 คือตำแหน่ง ที่เราจะเริ่มตัดและเลือกตัด 3 ตัวอักษรติดกัน
```

## การใช้ อาเรย์

Substring
ตัดสตริง

```csharp
string[] words = Warrantytemp.Split(' ');
int aa = words.Count();
MessageBox.Show("Count " + aa.ToString());
//foreach (string word in words)
//{
//    MessageBox.Show(word);
//    //MessageBox.Show(word[2].ToString() + "Type");
//}
txtWarranty.Text = Convert.ToString(words[0]);
ddlWarranty.Text = Convert.ToString(words[1]);
```

## ตัดคำ string C#

```csharp
                                                              public class Example
{
   public static void Main()
   {
      string[] separators = {",", ".", "!", "?", ";", ":", " "};
      string value = "The handsome, energetic, young dog was playing with his smaller, more lethargic litter mate.";
      string[] words = value.Split(separators, StringSplitOptions.RemoveEmptyEntries);
      foreach (var word in words)
         Console.WriteLine(word);
   }
}

string Value = "The handsome, energetic, young dog was playing with his smaller, more lethargic litter mate.";
string[] keyword = { "," };//{ ",", ".", "!", "?", ";", ":", " " };

string[] words = ClassLibrary.BaseClass.Cut_word(Value, keyword);
foreach (var word in words)
    Console.WriteLine(word);

                                                    // The example displays the following output:
                                                    //       The
                                                    //       handsome
                                                    //       energetic
                                                    //       young
                                                    //       dog
                                                    //       was
                                                    //       playing
                                                    //       with
                                                    //       his
                                                    //       smaller
                                                    //       more
                                                    //       lethargic
                                                    //       litter
                                                    //       mate
```

## ตัดคำ

```csharp
public static string Leftg(string param, int length)
{
    //we start at 0 since we want to get the characters starting from the
    //left and with the specified lenght and assign it to a variable
    string result = param.Substring(0, length);
    //return the result of the operation
    return result;
}
public static string Rightg(string param, int length)
{
    //start at the index based on the lenght of the sting minus
    //the specified lenght and assign it a variable
    string result = param.Substring(param.Length - length, length);
    //return the result of the operation
    return result;
}
```
