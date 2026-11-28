# پشت پردهٔ یک پیام — کدهای جلسه

کدهای دموی زنده و تمرین ارائهٔ «Socket Programming؛ از اولین بایت تا یک چت‌روم زنده».

- فقط Python 3.8 یا جدیدتر لازم است؛ هیچ بستهٔ اضافی نصب نمی‌شود.
- همهٔ کدها با Python 3.13 روی لینوکس اجرا و آزمایش شده‌اند.
- توضیحات داخل کد و پیام‌های چاپ‌شده در ترمینال عمداً انگلیسی‌اند، چون بیشتر ترمینال‌ها متن فارسی را درست نمایش نمی‌دهند. توضیح فارسی همه‌چیز در «راهنمای ارائه‌دهنده» و «برگهٔ تمرین» آمده است.
- روی ویندوز ممکن است به‌جای `python` لازم باشد `py` بنویسید.

## ساختار

| فایل | کاربرد |
|---|---|
| `demo/01_echo_server.py` | سرور echo تک‌کاربره با مراحل صریح socket، bind، listen، accept |
| `demo/01_echo_client.py` | کلاینت تعاملی برای echo server |
| `demo/02_stream_demo.py` | نشان دادن «جریان بایت» بودن TCP و Framing با خط جدید |
| `demo/03_udp_demo.py` | فرستنده و گیرندهٔ UDP |
| `demo/04_chat_server.py` | چت‌سرور چندکاربره با Thread |
| `demo/chat_client.py` | کلاینت چت برای همهٔ سیستم‌عامل‌ها (جایگزین nc) |
| `demo/05_raw_http.py` | فرستادن درخواست HTTP با دست روی یک Socket |
| `exercise/starter_server.py` | کد شروع تمرین با سه TODO |
| `exercise/solution_server.py` | راه‌حل مرجع تمرین (بعد از جلسه اضافه می‌شود) |
| `exercise/chat_client.py` | همان کلاینت چت، برای راحتی کنار تمرین |

## اجرای سریع

همهٔ دستورها از داخل پوشهٔ `demo` اجرا می‌شوند.

```bash
# echo server
python 01_echo_server.py            # terminal 1
python 01_echo_client.py            # terminal 2

# TCP byte stream vs. framing
python 02_stream_demo.py server     # terminal 1  (or: server --lines)
python 02_stream_demo.py client     # terminal 2

# UDP
python 03_udp_demo.py receiver      # terminal 1
python 03_udp_demo.py sender        # terminal 2

# chat room
python 04_chat_server.py            # add --host 0.0.0.0 to accept LAN clients
python chat_client.py 127.0.0.1 5000

# HTTP by hand
python -m http.server 8000          # in a folder with an index.html
python 05_raw_http.py 127.0.0.1 8000 /
```

## تمرین

```bash
cd exercise
python starter_server.py
python chat_client.py               # two or more terminals
```

در `starter_server.py` کلمهٔ TODO را جست‌وجو کنید. دستور کار کامل در «برگهٔ تمرین» است.

## خطاهای رایج

- `Address already in use`: اجرای قبلی سرور هنوز باز است؛ ببندیدش یا پورت دیگری بدهید (`--port 5050`).
- `Connection refused`: سرور اجرا نشده، پورت اشتباه است، یا سرور روی `127.0.0.1` است و شما از ماشین دیگری وصل می‌شوید.
- Ctrl+C روی ویندوز سرور را نمی‌بندد: Ctrl+Break بزنید یا پنجره را ببندید.

## هشدار

این سرورها برای یادگیری نوشته شده‌اند: نه رمزنگاری دارند، نه احراز هویت، نه سقف تعداد اتصال. سروری را که با `--host 0.0.0.0` اجرا کرده‌اید، بعد از کار ببندید.
