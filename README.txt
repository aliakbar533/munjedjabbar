# صفحة أ. منجد جبار — دليل التشغيل

## تشغيل محلي (PyCharm)

1. افتح مجلد `munjed` في PyCharm
2. افتح Terminal وشغّل:
   pip install -r requirements.txt
3. شغّل التطبيق:
   python app.py
4. افتح المتصفح: http://localhost:5000

---

## رفع مجاني على Render.com (رابط دائم باسمه)

1. ارفع المجلد على GitHub (مجاناً)
2. اذهب إلى https://render.com وسجّل دخول
3. New > Web Service > اختر الـ repo
4. الإعدادات:
   - Name: munjedjabbar  ← هذا سيكون الرابط
   - Build Command:  pip install -r requirements.txt
   - Start Command:  python app.py
5. انتظر دقيقتين، الرابط سيكون:
   https://munjedjabbar.onrender.com

6. بعد الرفع، عدّل هذا السطر في app.py:
   PAGE_URL = "https://munjedjabbar.onrender.com"
   ثم ارفع مرة ثانية — الباركود سيتحدث تلقائياً.

---
