# مكتبة pgeocode للغة APL

مكتبة pgeocode للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pgeocode`.

## التثبيت

```
عمار مكتبة تحميل pgeocode
```

أو من داخل مشروعك:

```apl
استورد pgeocode
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pgeocode`، فلازم تكون متسطبة:

```
pip install pgeocode
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 6، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بجيوكود_جيو_ديستانك` | `pgeocode.GeoDistance` | دالة |
| `بجيوكود_جيو_ديستانك_كويري_بوستال_كود` | `pgeocode.GeoDistance.query_postal_code` | دالة |
| `بجيوكود_نوميناتيم` | `pgeocode.Nominatim` | دالة |
| `بجيوكود_نوميناتيم_كويري_بوستال_كود` | `pgeocode.Nominatim.query_postal_code` | دالة |
| `بجيوكود_نوميناتيم_كويري_لوكاتيون` | `pgeocode.Nominatim.query_location` | دالة |
| `بجيوكود_هافيرسين_ديستانك` | `pgeocode.haversine_distance` | دالة |
| `بجيوكود_EARTH_راديوس` | `pgeocode.EARTH_RADIUS` | ثابت |
| `بجيوكود_ستوراج_DIR` | `pgeocode.STORAGE_DIR` | ثابت |
