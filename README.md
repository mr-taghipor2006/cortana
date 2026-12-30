# Cortana

### A Modular AI Assistant Architecture

Cortana is an experimental project focused on building a modular, extensible AI assistant architecture.

The long-term goal is to create an intelligent system that can understand user requests, process information, use memory, perceive its environment, make decisions, and interact with different devices and robots.

## Current Development Status

Cortana is currently in its early development stage.

The initial implementation focuses on building a reliable core architecture, request management, integration testing, and system diagnostics.

The current core architecture includes:

- **CortanaBrain:** Core request processing and activation management.
- **CortanaRequest:** Structured and validated requests with unique IDs.
- **CortanaOrchestrator:** Coordinates request processing and handles execution flow.
- **CortanaRequestTracker:** Tracks request states and validates state transitions.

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

## Diagnostics & Testing

Cortana includes a diagnostic system designed to evaluate the health and behavior of its core modules, integrations, and overall system structure.

The diagnostic architecture currently consists of three levels:

1. **Core Diagnostics:** Evaluates individual core modules and their behavior.
2. **Integration Diagnostics:** Tests how different components work together, including the core request processing flow.
3. **System Diagnostics:** Provides an overview of subsystem health and implementation status.

The system diagnostic identifies subsystems that have not yet been implemented and reports them as `NOT IMPLEMENTED`.

These statuses contribute to the overall system diagnostic result. Therefore, a `WARNING` status is expected while planned subsystems remain unimplemented.

### Running Tests

Run the complete test suite using:

```bash
python -m unittest discover -v
```

To run a specific test module:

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

هدف بلندمدت این پروژه، ساخت یک سیستم هوشمند است که بتواند درخواست‌های کاربر را درک کند، اطلاعات را پردازش کند، از حافظه استفاده کند، محیط اطراف خود را تشخیص دهد، تصمیم‌گیری کند و با دستگاه‌ها و ربات‌های مختلف تعامل داشته باشد.

## وضعیت فعلی توسعه

کورتانا در حال حاضر در مراحل اولیه توسعه قرار دارد.

تمرکز پیاده‌سازی فعلی بر ایجاد یک معماری هسته قابل اعتماد، مدیریت درخواست‌ها، تست ارتباط بین اجزا و سیستم عیب‌یابی است.

معماری اولیه هسته شامل بخش‌های زیر است:

- **CortanaBrain:** هسته پردازش درخواست‌ها و مدیریت وضعیت فعال‌بودن.
- **CortanaRequest:** ساختار استاندارد و اعتبارسنجی درخواست‌ها همراه با شناسه یکتا.
- **CortanaOrchestrator:** هماهنگ‌کننده پردازش درخواست‌ها و مدیریت جریان اجرا.
- **CortanaRequestTracker:** مدیریت وضعیت درخواست‌ها و کنترل ترتیب تغییر وضعیت‌ها.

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
- ثبت جزئیات خطاها و شکست تست‌ها
- آمار اجرای تست‌ها
- شناسایی زیرسیستم‌های پیاده‌سازی‌نشده
- گزارش‌های عیب‌یابی سلسله‌مراتبی

## سیستم عیب‌یابی و تست

کورتانا دارای یک ساختار عیب‌یابی است که برای ارزیابی عملکرد و وضعیت ماژول‌های هسته، ارتباط بین اجزا و ساختار کلی سیستم طراحی شده است.

این ساختار در حال حاضر از سه سطح تشکیل شده است:

۱. **Core Diagnostics:** بررسی عملکرد و رفتار ماژول‌های مستقل هسته.

۲. **Integration Diagnostics:** بررسی نحوه همکاری اجزای مختلف، از جمله جریان کامل پردازش درخواست‌ها.

۳. **System Diagnostics:** ارائه نمای کلی از وضعیت زیرسیستم‌ها و میزان پیاده‌سازی آن‌ها.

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

ساختار فعلی پوشه‌های اصلی پروژه در بخش انگلیسی نمایش داده شده است.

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