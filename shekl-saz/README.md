<div align="center">

# 🔷 Shekl-Saz | شکل‌ساز

**A terminal shape studio written in pure Python — 50 shapes, OOP design, blue-green CLI**

![Python](https://img.shields.io/badge/Python-3.8%2B-0087ff?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-00d7af)
![License](https://img.shields.io/badge/license-MIT-00ffaf)

<img src="docs/menu.png" alt="Main menu of Shekl-Saz" width="720">

</div>

<div dir="rtl">

## 📖 معرفی

**شکل‌ساز** یک برنامه ترمینالی است که ۵۰ شکل هندسی و طرح پیکسلی را با کاراکتر و رنگ دلخواه رسم می‌کند و **مساحت** و **محیط** هر کدام را نشان می‌دهد. متن‌های برنامه **فینگلیش** هستند تا در هر ترمینالی بدون به‌هم‌ریختگی نمایش داده شوند.

برنامه فقط از **کتابخانه استاندارد پایتون** استفاده می‌کند؛ هیچ رابط گرافیکی (GUI) و هیچ کتابخانه گرافیکی در آن به کار نرفته است.

## ✨ امکانات

- 🔢 انتخاب شکل با عدد (۱ تا ۵۰)، مثلاً `1` مربع و `6` شش‌ضلعی
- 📐 دریافت ابعاد دلخواه (عرض، ارتفاع، شعاع، ضلع و ...)
- 🎨 ۱۱ رنگ، شامل طیف آبی‌سبز و رنگین‌کمان
- ✏️ ۱۲ کاراکتر آماده به‌علاوه کاراکتر دلخواه
- 🔲 دو سبک رسم: توپر و توخالی
- 🕘 تاریخچه ماندگار با امکان رسم دوباره و پاک کردن
- ❓ بخش راهنما همراه با انتخاب رنگ
- ⚡ اجرای مستقیم از خط فرمان، بدون منو
- 🧱 معماری شی‌گرا: انتزاع، وراثت و چندریختی

<div align="center">
<img src="docs/shapes.png" alt="Hexagon, heart and rocket drawn in the terminal" width="480">
</div>

## 🚀 نصب و اجرا

پیش‌نیاز: پایتون ۳٫۸ یا بالاتر. نصب هیچ پکیجی لازم نیست.

<div dir="ltr">

```bash
git clone https://github.com/IM4N-RTX/Python-project-.git
cd Python-project-/shekl-saz
python main.py
```

</div>

در ویندوز می‌توانید `py main.py` و در لینوکس یا مک `python3 main.py` را اجرا کنید.

## 🎮 روش استفاده

۱. شماره شکل را وارد کنید.
۲. ابعاد را وارد کنید (با `Enter` مقدار پیش‌فرض انتخاب می‌شود).
۳. کاراکتر، رنگ و سبک را انتخاب کنید.
۴. شکل همراه با ویژگی‌ها، مساحت و محیط نمایش داده می‌شود.

| دستور | کار |
|:---:|---|
| `1` تا `50` | ساخت شکل |
| `h` | راهنما و انتخاب رنگ |
| `t` | تاریخچه (شماره: رسم دوباره، `p`: پاک کردن) |
| `r` | تغییر کاراکتر، رنگ و سبک |
| `b` | بازگشت، در میانه سؤال‌ها |
| `q` | خروج (`Ctrl+C` هم کار می‌کند) |

نمونه رسم مثلث با قاعده ۱۱ و ارتفاع ۶:

<div dir="ltr">

```text
          *
        * * *
      * * * * *
    * * * * * * *
  * * * * * * * * *
* * * * * * * * * * *
```

</div>

> **نکته درباره اندازه:** هر خانه شکل دو ستون ترمینال را می‌گیرد تا مربع واقعاً مربع دیده شود. اگر ترمینال باریک باشد، شکل به‌صورت فشرده رسم می‌شود.

## ⚡ اجرای مستقیم از خط فرمان

<div dir="ltr">

```bash
python main.py --list                        # list of shapes and their inputs
python main.py -s 1 -p 10                    # square, side 10
python main.py -s 2 -p 20 8 -k "#" -r sabz   # 20x8 rectangle, green '#'
python main.py -s 6 --tukhali                # hollow hexagon
python main.py --help
```

</div>

| گزینه | توضیح |
|---|---|
| `-s N` | شماره شکل |
| `-p ...` | ابعاد، به همان ترتیبی که `--list` نشان می‌دهد |
| `-k C` | کاراکتر رسم |
| `-r NAME` | رنگ |
| `--tukhali` | فقط لبه شکل |
| `-l` یا `--list` | فهرست شکل‌ها |
| `--no-color` | خروجی بدون رنگ |
| `--version` | نسخه برنامه |

## 🎨 رنگ‌ها و کاراکترها

**رنگ‌ها:** `abi-sabz` (پیش‌فرض)، `abi`، `sabz`، `firoozei`، `ghermez`، `narenji`، `zard`، `banafsh`، `soorati`، `sefid`، `rangin-kaman`

**کاراکترها:** `█ ▓ ▒ ░ * # @ ● ◆ ■ + o` و هر کاراکتر دلخواه دیگر (حتی بیشتر ایموجی‌های تک‌کاراکتری)

## 📋 فهرست ۵۰ شکل

### 📐 اشکال هندسی

| شماره | نام | در برنامه | ورودی‌ها (محدوده) |
|:---:|---|---|---|
| 1 | مربع | Morabba | ضلع (2 تا 40) |
| 2 | مستطیل | Mostatil | عرض (2 تا 60)، ارتفاع (2 تا 40) |
| 3 | مثلث متساوی‌الساقین | Mosallas | قاعده (3 تا 59)، ارتفاع (2 تا 40) |
| 4 | دایره | Dayere | شعاع (2 تا 20) |
| 5 | لوزی | Lowzi | قطر افقی (3 تا 59)، قطر عمودی (3 تا 39) |
| 6 | شش‌ضلعی | Shesh-Zelei | ضلع (3 تا 22) |
| 7 | پنج‌ضلعی | Panj-Zelei | ضلع (4 تا 24) |
| 8 | هشت‌ضلعی | Hasht-Zelei | ضلع (3 تا 16) |
| 9 | بیضی | Beyzi | شعاع افقی (2 تا 29)، شعاع عمودی (2 تا 19) |
| 10 | مثلث قائم‌الزاویه | Mosallas-e Ghaem | قاعده (2 تا 60)، ارتفاع (2 تا 40) |
| 11 | ذوزنقه | Zoozanaghe | قاعده بالا (1 تا 58)، قاعده پایین (3 تا 60)، ارتفاع (2 تا 40) |
| 12 | متوازی‌الاضلاع | Motevazi-ol-Azla | قاعده (2 تا 40)، ارتفاع (2 تا 40)، شیب (0 تا 20) |
| 13 | ستاره | Setare | شعاع (6 تا 22) |
| 14 | حلقه | Halghe | شعاع بیرونی (3 تا 20)، شعاع داخلی (1 تا 19) |
| 15 | به‌علاوه | Be-alave | طول (3 تا 39)، ضخامت (1 تا 37) |
| 16 | فلش | Felesh | طول (6 تا 60)، عرض (3 تا 39) |
| 17 | قلب | Ghalb | عرض (7 تا 45) |
| 18 | هلال | Helal | شعاع (4 تا 20) |

### 🌀 طرح‌ها

| شماره | نام | در برنامه | ورودی‌ها (محدوده) |
|:---:|---|---|---|
| 19 | صفحه شطرنج | Shatranji | تعداد خانه (2 تا 12)، اندازه هر خانه (1 تا 3) |
| 20 | مارپیچ | Marpich | اندازه (5 تا 39) |
| 21 | موج | Mowj | عرض (8 تا 60)، دامنه (1 تا 12) |
| 22 | ساعت شنی | Saat-e Sheni | عرض (3 تا 59)، ارتفاع (3 تا 39) |
| 23 | پله | Pelle | تعداد پله (2 تا 12)، اندازه هر پله (1 تا 3) |

### 🎮 بازی

| شماره | نام | در برنامه | ورودی‌ها (محدوده) |
|:---:|---|---|---|
| 24 | شمشیر | Shamshir | عرض (11 تا 60)، ارتفاع (16 تا 40) |
| 25 | سپر | Separ | عرض (15 تا 60)، ارتفاع (15 تا 40) |
| 26 | تاج | Taj | عرض (17 تا 60)، ارتفاع (11 تا 40) |
| 27 | جام قهرمانی | Jaam-e Ghahremani | عرض (17 تا 60)، ارتفاع (14 تا 40) |
| 28 | تاس | Taas | عرض (13 تا 60)، ارتفاع (13 تا 40) |
| 29 | دسته بازی | Daste-ye Bazi | عرض (21 تا 60)، ارتفاع (9 تا 40) |
| 30 | صندوق گنج | Sandogh-e Ganj | عرض (19 تا 60)، ارتفاع (12 تا 40) |
| 31 | کلید | Kelid | عرض (21 تا 60)، ارتفاع (8 تا 40) |
| 32 | معجون جادویی | Majoon-e Jadooyi | عرض (13 تا 60)، ارتفاع (15 تا 40) |
| 33 | بمب | Bomb | عرض (15 تا 60)، ارتفاع (15 تا 40) |
| 34 | قلعه | Ghal'e | عرض (19 تا 60)، ارتفاع (13 تا 40) |

### 🚗 وسایل نقلیه

| شماره | نام | در برنامه | ورودی‌ها (محدوده) |
|:---:|---|---|---|
| 35 | ماشین | Mashin | عرض (23 تا 60)، ارتفاع (8 تا 40) |
| 36 | کامیون | Kamion | عرض (23 تا 60)، ارتفاع (10 تا 40) |
| 37 | اتوبوس | Otobus | عرض (23 تا 60)، ارتفاع (11 تا 40) |
| 38 | هواپیما | Havapeyma | عرض (17 تا 60)، ارتفاع (15 تا 40) |
| 39 | موشک | Mooshak | عرض (13 تا 60)، ارتفاع (18 تا 40) |
| 40 | قایق بادبانی | Ghayegh | عرض (19 تا 60)، ارتفاع (14 تا 40) |
| 41 | قطار | Ghatar | عرض (23 تا 60)، ارتفاع (12 تا 40) |
| 42 | هلیکوپتر | Helikopter | عرض (23 تا 60)، ارتفاع (9 تا 40) |

### 💻 تکنولوژی

| شماره | نام | در برنامه | ورودی‌ها (محدوده) |
|:---:|---|---|---|
| 43 | لپ‌تاپ | Laptop | عرض (21 تا 60)، ارتفاع (11 تا 40) |
| 44 | پنجره ترمینال | Terminal | عرض (21 تا 60)، ارتفاع (12 تا 40) |
| 45 | موبایل | Mobile | عرض (11 تا 60)، ارتفاع (16 تا 40) |
| 46 | وای‌فای | WiFi | عرض (19 تا 60)، ارتفاع (11 تا 40) |
| 47 | ابر | Abr (Cloud) | عرض (19 تا 60)، ارتفاع (10 تا 40) |
| 48 | دیتابیس | Database | عرض (15 تا 60)، ارتفاع (14 تا 40) |
| 49 | پردازنده | Pardazande (CPU) | عرض (17 تا 60)، ارتفاع (17 تا 40) |
| 50 | ربات | Robot | عرض (15 تا 60)، ارتفاع (18 تا 40) |

طرح‌های پیکسلی (۲۴ تا ۵۰) اختصاصی همین پروژه‌اند و حداقل ابعادشان برابر اندازه اصلی طرح است تا جزئیات از بین نرود.

## 🧱 معماری شی‌گرا

کلاس والد `GeometricShape` (شکل هندسی) یک کلاس انتزاعی است و همه شکل‌ها از آن ارث می‌برند.

<div dir="ltr">

```mermaid
classDiagram
    direction LR
    class GeometricShape {
        <<abstract>>
        +name
        +unit
        +area()*
        +perimeter()*
        +grid()*
        +attributes()
        +render()
        +display()
    }
    class Polygon {
        <<abstract>>
        +vertices()*
        +area()
        +perimeter()
        +grid()
    }
    class CellShape {
        <<abstract>>
        +area()
        +perimeter()
    }
    GeometricShape <|-- Polygon
    GeometricShape <|-- CellShape
    GeometricShape <|-- Ellipse
    GeometricShape <|-- Ring
    GeometricShape <|-- Crescent
    Ellipse <|-- Circle
    Polygon <|-- Rectangle
    Rectangle <|-- Square
    Polygon <|-- Triangle
    Polygon <|-- RightTriangle
    Polygon <|-- Rhombus
    Polygon <|-- RegularPolygon
    RegularPolygon <|-- Pentagon
    RegularPolygon <|-- Hexagon
    RegularPolygon <|-- Octagon
    Polygon <|-- Trapezoid
    Polygon <|-- Parallelogram
    Polygon <|-- Star
    Polygon <|-- Cross
    Polygon <|-- Arrow
    Polygon <|-- Heart
    Polygon <|-- Hourglass
    Polygon <|-- Stairs
    CellShape <|-- PixelArt
    CellShape <|-- Chessboard
    CellShape <|-- Spiral
    CellShape <|-- Wave
```

</div>

| مفهوم | کاربرد در پروژه |
|---|---|
| **انتزاع** | `GeometricShape` متدهای `area` و `perimeter` و `grid` را اجباری می‌کند |
| **وراثت** | `Square ← Rectangle ← Polygon ← GeometricShape` |
| **چندریختی** | برنامه بدون دانستن نوع شکل، `display()` و `area()` را صدا می‌زند |
| **کپسوله‌سازی** | `History` خواندن و ذخیره تاریخچه را درون خودش نگه می‌دارد |

### فرمول‌های مساحت و محیط

| شکل | ویژگی‌ها | مساحت | محیط |
|---|---|:---:|:---:|
| مربع | `side` | <span dir="ltr">a²</span> | <span dir="ltr">4a</span> |
| مستطیل | `width, height` | <span dir="ltr">w·h</span> | <span dir="ltr">2(w+h)</span> |
| مثلث متساوی‌الساقین | `base, height` | <span dir="ltr">b·h / 2</span> | <span dir="ltr">b + 2√((b/2)² + h²)</span> |
| دایره | `radius` | <span dir="ltr">πr²</span> | <span dir="ltr">2πr</span> |
| بیضی | `radius_x, radius_y` | <span dir="ltr">πab</span> | تقریب رامانوجان |
| چندضلعی منتظم | `side` | <span dir="ltr">n·s² / (4·tan(π/n))</span> | <span dir="ltr">n·s</span> |
| حلقه | `outer, inner` | <span dir="ltr">π(R² − r²)</span> | <span dir="ltr">2π(R + r)</span> |
| سایر چندضلعی‌ها | ابعاد شکل | فرمول بند کفش (Shoelace) | مجموع طول ضلع‌ها |
| طرح‌های پیکسلی و الگوها | ابعاد طرح | تعداد خانه‌های پر | تعداد لبه‌های آزاد |

مساحت و محیط شکل‌های هندسی از **ابعاد واردشده** محاسبه می‌شود، نه از شمردن کاراکترهای روی صفحه (تصویر ترمینال تقریبی است).

### استفاده از کلاس‌ها در کد خودتان

<div dir="ltr">

```python
from shekl import theme
from shekl.geometry import Circle, Square, Triangle

theme.setup()
for shape in (Square(6), Triangle(11, 6), Circle(5)):
    print(shape, shape.area(), shape.perimeter())
    shape.display(char="*", color="sabz")
```

</div>

## 📁 ساختار پروژه

<div dir="ltr">

```text
shekl-saz/
├── main.py            # entry point and command-line arguments
├── shekl/
│   ├── base.py        # GeometricShape, Polygon, CellShape
│   ├── geometry.py    # geometric shape classes
│   ├── patterns.py    # chessboard, spiral, wave
│   ├── pixelart.py    # PixelArt class
│   ├── designs.py     # pixel design data
│   ├── registry.py    # the numbered catalog (1-50)
│   ├── app.py         # menu, help, history screen, settings
│   ├── history.py     # History class (JSON file)
│   ├── ui.py          # banner, titles, input
│   └── theme.py       # colors (ANSI)
├── tests/             # unittest tests
└── docs/              # screenshots
```

</div>

## 🕘 تاریخچه

۵۰ شکل آخر در فایل `.shekl_saz_history.json` داخل پوشه کاربر (Home) ذخیره می‌شود. برای تغییر مسیر، متغیر محیطی `SHEKL_HISTORY` را تنظیم کنید.

## 🧪 تست

<div dir="ltr">

```bash
python -m unittest -v
```

</div>

## ➕ افزودن شکل جدید

یک کلاس فرزند بسازید. برای چندضلعی‌ها نوشتن `vertices()` کافی است؛ رسم، مساحت و محیط خودکار انجام می‌شود.

<div dir="ltr">

```python
# shekl/geometry.py
class Kite(Polygon):
    name = "Badbadak"

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def vertices(self):
        w, h = self.width, self.height
        return [(w / 2, 0), (w, h / 3), (w / 2, h), (0, h / 3)]
```

</div>

سپس آن را به فهرست `_SHAPES` در `shekl/registry.py` اضافه کنید. شماره‌ها بر اساس ترتیب فهرست داده می‌شوند، و تعداد مورد انتظار در تست‌ها را هم به‌روز کنید.

## 🛠️ رفع اشکال

| مشکل | راه‌حل |
|---|---|
| به‌جای رنگ، کدهای عجیب دیده می‌شود | از Windows Terminal یا ترمینال VS Code استفاده کنید، یا `--no-color` بزنید |
| بعضی کاراکترها مربع خالی‌اند | فونت ترمینال را به Cascadia Mono تغییر دهید یا کاراکتر `#` را انتخاب کنید |
| شکل به‌هم می‌ریزد | پنجره ترمینال را بزرگ‌تر کنید یا ابعاد را کوچک‌تر بدهید |

## 🤝 مشارکت

پیشنهاد و Pull Request خوش‌آمد است. پیش از ارسال، تست‌ها را اجرا کنید.

## 📄 مجوز

این پروژه تحت مجوز [MIT](LICENSE) منتشر شده است.

</div>
