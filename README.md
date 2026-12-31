# Cortana

### A Modular AI Assistant Architecture

Cortana is an experimental project focused on building a modular, extensible AI assistant architecture.

The long-term goal is to develop an intelligent system capable of understanding user requests, processing information, using memory, perceiving its environment, making decisions, and interacting with different devices and robots.

## Current Development Status

Cortana is currently in its early development stage.

The current development focuses on establishing a reliable core architecture, structured request management, integration testing, and a hierarchical diagnostic system.

The implemented core architecture includes:

- **CortanaBrain:** Handles basic request processing and activation management.
- **CortanaRequest:** Provides structured, validated, and immutable requests with unique identifiers.
- **CortanaOrchestrator:** Coordinates request processing and manages the execution flow.
- **CortanaRequestTracker:** Tracks request lifecycle states and validates state transitions.

## Current Features

### Core Architecture

- Request validation
- Unique request identifiers
- Immutable request objects
- Brain activation and deactivation
- Configurable in-memory message limit
- Request lifecycle management
- Duplicate request prevention
- Valid and invalid state transition handling
- Processing error handling

### Diagnostics and Testing

- Core module diagnostic testing
- Integration diagnostic testing
- System-level diagnostic reporting
- Detailed failure and error tracking
- Test execution statistics
- Detection of unimplemented subsystems
- Hierarchical diagnostic reports
- Diagnostic report data validation
- Validation of issue structures and fields
- Detection of circular references in diagnostic report hierarchies
- Validation of test counters and accuracy calculations

## Diagnostics & Testing

Cortana includes a diagnostic system designed to evaluate the behavior and implementation status of its core modules, integrations, and overall system structure.

The diagnostic architecture currently consists of three levels:

1. **Core Diagnostics:** Evaluates individual core modules and their behavior.
2. **Integration Diagnostics:** Evaluates how different components work together, including the core request processing flow.
3. **System Diagnostics:** Provides an overview of subsystem health and implementation status.

Diagnostic reports support hierarchical structures, allowing individual diagnostic results to be combined into higher-level reports.

The diagnostic report structure validates its data, including status values, counters, issue fields, and child reports. Circular references in report hierarchies are also rejected.

The system diagnostic identifies subsystems that have not yet been implemented and reports them as `NOT IMPLEMENTED`.

These statuses contribute to the overall system diagnostic result. Therefore, a `WARNING` status is expected while planned subsystems remain unimplemented.

### Running Tests

Run the complete test suite:

```bash
python -m unittest discover -v
```

Run a specific test module:

```bash
python -m unittest -v tests.integration.test_core_request_flow
```

## Planned Architecture

The long-term architecture is planned around eight independent subsystems:

1. Cognitive Engine
2. Memory
3. Perception
4. Planning
5. Action System
6. Device Layer
7. Interface
8. Security & Control

These subsystems are part of the planned architecture and are not yet fully implemented.

## Project Structure

```text
Cortana/
├── src/
│   └── core/
│       ├── brain.py
│       ├── orchestrator.py
│       ├── request.py
│       └── request_tracker.py
│
├── tests/
│   ├── diagnostics/
│   │   ├── diagnostic_report.py
│   │   ├── diagnostic_test_result.py
│   │   └── test_diagnostic_report.py
│   │
│   ├── integration/
│   │   ├── core_request_flow_diagnostic.py
│   │   ├── integration_diagnostic.py
│   │   ├── test_core_request_flow.py
│   │   └── test_integration_diagnostic.py
│   │
│   ├── modules/
│   │   ├── test_brain.py
│   │   ├── test_core_diagnostic.py
│   │   ├── test_orchestrator.py
│   │   ├── test_request.py
│   │   └── test_request_tracker.py
│   │
│   ├── system/
│   │   ├── system_diagnostic.py
│   │   └── test_system_diagnostic.py
│   │
│   └── test_core_flow.py
│
├── main.py
├── .gitignore
└── README.md
```

## Technology

- Python
- Object-Oriented Programming
- Modular Software Architecture
- Unit Testing
- Integration Testing
- Diagnostic and Error Reporting
- Git and GitHub

## Project Vision

Cortana is being developed as a modular intelligent system that can eventually connect to different devices, robots, sensors, and user interfaces.

The architecture is designed to support independent development, testing, and future expansion of its subsystems.

The long-term objective is to develop a flexible AI architecture capable of integrating cognitive processing, perception, memory, planning, and interaction with external devices.

## Disclaimer

This project is experimental and under active development.

Cortana is not yet a complete AI assistant or a production-ready robotics control system. Several planned subsystems have not yet been implemented.

---

# ترجمه به زبان فارسی

## کورتانا چیست؟

کورتانا یک پروژه آزمایشی با هدف ساخت یک معماری هوش مصنوعی ماژولار و قابل توسعه است.

هدف بلندمدت این پروژه، توسعه یک سیستم هوشمند است که بتواند درخواست‌های کاربر را درک کند، اطلاعات را پردازش کند، از حافظه استفاده کند، محیط اطراف خود را تشخیص دهد، تصمیم‌گیری کند و با دستگاه‌ها و ربات‌های مختلف تعامل داشته باشد.

## وضعیت فعلی توسعه

کورتانا در حال حاضر در مراحل اولیه توسعه قرار دارد.

تمرکز توسعه فعلی بر ایجاد یک معماری هسته قابل اعتماد، مدیریت ساختاریافته درخواست‌ها، تست یکپارچگی و توسعه یک سیستم عیب‌یابی سلسله‌مراتبی است.

معماری پیاده‌سازی‌شده هسته شامل بخش‌های زیر است:

- **CortanaBrain:** مسئول پردازش اولیه درخواست‌ها و مدیریت وضعیت فعال‌بودن.
- **CortanaRequest:** ساختار استاندارد، اعتبارسنجی‌شده و تغییرناپذیر برای درخواست‌ها همراه با شناسه یکتا.
- **CortanaOrchestrator:** هماهنگ‌کننده پردازش درخواست‌ها و مدیریت جریان اجرا.
- **CortanaRequestTracker:** مدیریت چرخه عمر درخواست‌ها و اعتبارسنجی تغییر وضعیت‌ها.

## قابلیت‌های پیاده‌سازی‌شده

### معماری هسته

- اعتبارسنجی درخواست‌ها
- تولید شناسه یکتا برای درخواست‌ها
- ایجاد درخواست‌های تغییرناپذیر (Immutable)
- فعال و غیرفعال‌سازی Brain
- محدودیت قابل تنظیم برای تعداد پیام‌های ذخیره‌شده در حافظه داخلی
- مدیریت چرخه عمر درخواست‌ها
- جلوگیری از ثبت درخواست تکراری
- کنترل انتقال‌های مجاز و غیرمجاز وضعیت
- مدیریت خطاهای پردازش

### عیب‌یابی و تست

- تست عیب‌یابی ماژول‌های هسته
- تست عیب‌یابی ارتباط بین اجزا
- گزارش‌گیری عیب‌یابی در سطح سیستم
- ثبت جزئیات شکست تست‌ها و خطاها
- آمار اجرای تست‌ها
- شناسایی زیرسیستم‌های پیاده‌سازی‌نشده
- گزارش‌های عیب‌یابی سلسله‌مراتبی
- اعتبارسنجی داده‌های گزارش عیب‌یابی
- اعتبارسنجی ساختار و فیلدهای خطاها
- شناسایی ارجاعات چرخه‌ای در ساختار سلسله‌مراتبی گزارش‌ها
- اعتبارسنجی شمارنده‌های تست و محاسبه دقت

## سیستم عیب‌یابی و تست

کورتانا دارای یک سیستم عیب‌یابی است که برای ارزیابی رفتار و وضعیت پیاده‌سازی ماژول‌های هسته، ارتباط بین اجزا و ساختار کلی سیستم طراحی شده است.

این ساختار در حال حاضر از سه سطح تشکیل شده است:

۱. **Core Diagnostics:** بررسی عملکرد و رفتار ماژول‌های مستقل هسته.

۲. **Integration Diagnostics:** بررسی نحوه همکاری اجزای مختلف، از جمله جریان پردازش درخواست‌ها.

۳. **System Diagnostics:** ارائه نمای کلی از وضعیت زیرسیستم‌ها و میزان پیاده‌سازی آن‌ها.

گزارش‌های عیب‌یابی از ساختار سلسله‌مراتبی پشتیبانی می‌کنند؛ بنابراین نتایج گزارش‌های مستقل می‌توانند در گزارش‌های سطح بالاتر تجمیع شوند.

ساختار گزارش عیب‌یابی، داده‌های خود را اعتبارسنجی می‌کند. این اعتبارسنجی شامل مقادیر وضعیت، شمارنده‌ها، فیلدهای خطا و گزارش‌های فرزند است. ارجاعات چرخه‌ای در ساختار گزارش‌ها نیز شناسایی و رد می‌شوند.

سیستم عیب‌یابی، زیرسیستم‌هایی را که هنوز پیاده‌سازی نشده‌اند با وضعیت `NOT IMPLEMENTED` مشخص می‌کند.

این وضعیت‌ها در نتیجه کلی عیب‌یابی سیستم تأثیر دارند؛ بنابراین تا زمانی که زیرسیستم‌های برنامه‌ریزی‌شده پیاده‌سازی نشده باشند، نمایش وضعیت `WARNING` طبیعی است.

### اجرای تست‌ها

برای اجرای تمام تست‌های پروژه:

```bash
python -m unittest discover -v
```

برای اجرای یک ماژول تست مشخص:

```bash
python -m unittest -v tests.integration.test_core_request_flow
```

## معماری برنامه‌ریزی‌شده

معماری بلندمدت کورتانا بر اساس هشت زیرسیستم مستقل طراحی شده است:

۱. موتور شناختی (Cognitive Engine)

۲. حافظه (Memory)

۳. ادراک و دریافت اطلاعات محیط (Perception)

۴. برنامه‌ریزی و تصمیم‌گیری (Planning)

۵. سیستم اجرای عملیات (Action System)

۶. لایه اتصال به دستگاه‌ها (Device Layer)

۷. رابط کاربری و تعامل (Interface)

۸. امنیت و کنترل (Security & Control)

این بخش‌ها در معماری آینده پروژه در نظر گرفته شده‌اند و هنوز به‌طور کامل پیاده‌سازی نشده‌اند.

## ساختار پروژه

ساختار فعلی پوشه‌ها و فایل‌های اصلی پروژه در بخش انگلیسی نمایش داده شده است.

## فناوری‌های مورد استفاده

- Python
- برنامه‌نویسی شیءگرا
- معماری نرم‌افزار ماژولار
- تست واحد (Unit Testing)
- تست یکپارچگی (Integration Testing)
- سیستم عیب‌یابی و گزارش خطا
- Git و GitHub

## چشم‌انداز پروژه

کورتانا به‌عنوان یک سیستم هوشمند و ماژولار توسعه داده می‌شود که در آینده بتواند به دستگاه‌های مختلف، ربات‌ها، حسگرها و رابط‌های کاربری متصل شود.

معماری پروژه به‌گونه‌ای طراحی شده است که هر زیرسیستم بتواند به‌صورت مستقل توسعه پیدا کند، مورد آزمایش قرار گیرد و در آینده ارتقا یابد.

هدف بلندمدت، توسعه یک معماری هوش مصنوعی انعطاف‌پذیر با قابلیت یکپارچه‌سازی پردازش شناختی، ادراک، حافظه، برنامه‌ریزی و تعامل با دستگاه‌های خارجی است.

## توضیحات

این پروژه آزمایشی و در حال توسعه است.

کورتانا هنوز یک دستیار هوش مصنوعی کامل یا یک سیستم آماده برای کنترل ربات در محیط واقعی نیست. تعدادی از زیرسیستم‌های برنامه‌ریزی‌شده هنوز پیاده‌سازی نشده‌اند.

---

**نام پروژه:** Cortana

**وضعیت:** مراحل اولیه توسعه و پیاده‌سازی معماری هسته