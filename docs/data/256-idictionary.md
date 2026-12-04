---
title: "IDictionary"
category: data
tags: ["Dictionary"]
aliases: []
languages: ["csharp"]
source_rows: ["3.102"]
---

# IDictionary

```csharp
IDictionary<string, bool> Dic_Permisstion = new Dictionary<string, bool>();
Dic_Permisstion.Add(ClassLibrary.BaseClass.TSt(item), true);

// Store keys in a List.
var list = new List<string>(Dic_Permisstion.Keys);
// Loop through the List.
foreach (string key in list)
{
    Console.WriteLine("KEY FROM LIST: " + key);
}
```
