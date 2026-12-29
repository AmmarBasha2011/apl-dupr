Last updated: 2026-12-08

# مكتبة dupr للغة APL

مكتبة dupr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dupr`.

## التثبيت

```
عمار مكتبة تحميل dupr
```

أو من داخل مشروعك:

```apl
استورد dupr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dupr`، فلازم تكون متسطبة:

```
pip install dupr
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 14، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوبر_DUPR` | `dupr.DUPR` | دالة |
| `دوبر_DUPR_جلب_بلير` | `dupr.DUPR.get_player` | دالة |
| `دوبر_DUPR_جلب_كلوب_ميمبيرس` | `dupr.DUPR.get_club_members` | دالة |
| `دوبر_DUPR_سيرتش_بليرس` | `dupr.DUPR.search_players` | دالة |
| `دوبر_اوث_دوبر_اوث` | `dupr.auth.DuprAuth` | دالة |
| `دوبر_اوث_دوبر_ريفريش_توكين` | `dupr.auth.DuprRefreshToken` | دالة |
| `دوبر_اوث_دوبر_يميل_باسورد` | `dupr.auth.DuprEmailPassword` | دالة |
| `دوبر_هتب_كلينت_دوبر_هتب_كلينت` | `dupr.http_client.DuprHttpClient` | دالة |
| `دوبر_هتب_كلينت_دوبر_هتب_كلينت_بوست` | `dupr.http_client.DuprHttpClient.post` | دالة |
| `دوبر_هتب_كلينت_دوبر_هتب_كلينت_جلب` | `dupr.http_client.DuprHttpClient.get` | دالة |
| `دوبر_هتب_كلينت_دوبر_هتب_كلينت_جلب_يكسبيري_تاريخ` | `dupr.http_client.DuprHttpClient.get_expiry_date` | دالة |
| `دوبر_هتب_كلينت_دوبر_هتب_كلينت_ريفريش_توكينس` | `dupr.http_client.DuprHttpClient.refresh_tokens` | دالة |
| `دوبر_يكسيبتيونس_دوبر_استثناء` | `dupr.exceptions.DuprException` | دالة |
| `دوبر_يكسيبتيونس_دوبر_هتب_استثناء` | `dupr.exceptions.DuprHttpException` | دالة |
| `دوبر_هتب_كلينت_توكينس_PATH` | `dupr.http_client.TOKENS_PATH` | ثابت |
| `دوبر_هتب_كلينت_دوبر_هتب_كلينت_API_HOST` | `dupr.http_client.DuprHttpClient.API_HOST` | ثابت |
