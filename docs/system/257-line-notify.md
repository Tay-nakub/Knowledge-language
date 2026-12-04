---
title: "ส่งข้อความ Line Notify"
category: system
tags: ["line notify", "http"]
aliases: []
languages: ["csharp"]
source_rows: ["3.103"]
---

# ส่งข้อความ Line Notify

```csharp
//Line notify
     public void Send_to_lineNotify(string msg)
     {
#region  แบบที่ 1
             // I google it and find this 3lines as being helpful - THEY ARE NOT HELPING AT ALL
             ServicePointManager.Expect100Continue = true;
             ServicePointManager.DefaultConnectionLimit = 9999;
             //ServicePointManager.SecurityProtocol = SecurityProtocolType.Ssl3 | SecurityProtocolType.Tls;
             ServicePointManager.Expect100Continue = true;
             ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls
                 | SecurityProtocolType.Tls11
                 | SecurityProtocolType.Tls12
                 | SecurityProtocolType.Ssl3;
             //(In my VS2010, I only see Ssl3 and Tls,that's it - this may be the cause?)

             var request = (HttpWebRequest)WebRequest.Create("https://notify-api.line.me/api/notify");
             var postData = string.Format("message={0}", msg);
             var data = Encoding.UTF8.GetBytes(postData);

             request.Method = "POST";
             request.ContentType = "application/x-www-form-urlencoded";
             request.ContentLength = data.Length;
             request.Headers.Add("Authorization", "Bearer " + token);

             using (var stream = request.GetRequestStream()) stream.Write(data, 0, data.Length);
             var response = (HttpWebResponse)request.GetResponse();
             var responseString = new StreamReader(response.GetResponseStream()).ReadToEnd();

             #endregion

 #region  แบบที่ 2

             // I google it and find this 3lines as being helpful - THEY ARE NOT HELPING AT ALL
             ServicePointManager.Expect100Continue = true;
             ServicePointManager.DefaultConnectionLimit = 9999;
             //ServicePointManager.SecurityProtocol = SecurityProtocolType.Ssl3 | SecurityProtocolType.Tls;
             ServicePointManager.Expect100Continue = true;
             ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls
                 | SecurityProtocolType.Tls11
                 | SecurityProtocolType.Tls12
                 | SecurityProtocolType.Ssl3;
             //(In my VS2010, I only see Ssl3 and Tls,that's it - this may be the cause?)
             HttpWebRequest request = (HttpWebRequest)WebRequest.Create("https://notify-api.line.me/api/notify");
             request.Method = "POST";
             request.ContentType = "application/x-www-form-urlencoded";
             request.Headers.Add("Authorization", "Bearer " + token);
             StringBuilder postData = new StringBuilder();
             postData.Append("filter_type=" + HttpUtility.UrlEncode(msg));
             request.ContentLength = postData.ToString().Length;

             using (var streamWriter = new StreamWriter(request.GetRequestStream()))
             {
                 streamWriter.Write(postData);
                 streamWriter.Flush();
             }

             var httpResponse = (HttpWebResponse)request.GetResponse();
             using (var streamReader = new StreamReader(httpResponse.GetResponseStream()))
             {
                 var result = streamReader.ReadToEnd();
             }

             #endregion

         }
         catch (Exception ex)
         {
             Console.WriteLine(ex.ToString());
         }
     }
```
