# AI Video Studio — Telegram Mini App starter

## Hozirgi holat
Bu loyiha Telegram Mini App uchun ishlaydigan boshlang‘ich interfeys va FastAPI backend beradi.
**Haqiqiy AI video generatsiya hali ulanmagan.** `DEMO_MODE=true` rejimida tugma demo javobini ko‘rsatadi.

## Render
- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Environment: `DEMO_MODE=true`

## Telegram Mini App
Render HTTPS URL olgandan keyin BotFather → /mybots → bot → Bot Settings → Menu Button yoki Mini App sozlamasiga URL kiriting.

## Haqiqiy AI ulash
AI video provayder tanlangandan keyin uning API kaliti server Environment Variables bo‘limiga qo‘shiladi. Kalitni brauzer JavaScript kodiga yoki GitHub'ga yozmang.
