# مسح ثغرات XSS - الهدف التعليمي

## Overview
This repository contains an enhanced Cross-Site Scripting (XSS) scanner designed for **educational purposes only**. تم تصميم هذا الأداة للأغراض التعليمية فقط.

The tool is intended for learning about web security vulnerabilities and should only be used in authorized testing environments with proper permission. الأداة مخصصة للتعلم عن ثغرات أمان الويب ويجب استخدامها فقط في بيئات الاختبار المصرح بها مع التصريح المناسب.

## Features
مميزات الأداة:
- **Website crawling** to discover all reachable links - تجوّل الموقع لاكتشاف جميع الروابط القابلة للوصول
- **Form-based XSS testing** - Injects payloads into HTML form fields - اختبار XSS القائم على النماذج - حقن الحمولة في حقول HTML
- **URL parameter XSS testing** - Tests query parameters for reflected XSS - اختبار معايير URL - اختبار معايير الاستعلام للعكس المنعكس XSS
- **Bilingual reporting** - Results displayed in both Arabic and English - التقارير ثنائية اللغة - تظهر النتائج باللغتين العربية والإنجليزية
- **Educational warnings** - Clear disclaimers about proper usage - تحذيرات تعليمية - تنبيهات واضحة حول الاستخدام المناسب
- **Error handling** - Graceful failure with informative messages - معالجة الأخطاء - فشل لطيف مع رسائل informative

## Warning
⚠️ **Educational Purpose Only**
تنبيه: الغرض التعليمي فقط

This tool is for educational purposes only. Use only in authorized testing environments with proper permission. تم تطوير هذه الأداة للأغراض التعليمية فقط. استخدمها فقط في بيئات الاختبار المصرح بها مع التصريح المناسب.

Unauthorized testing of websites or systems is illegal and unethical. Always obtain explicit permission before testing any target. إن اختبار مواقع الويب أو الأنظمة دون'autorization غير قانوني وأخلاقي always. احصل always على تصريح صريح قبل اختبار أي Target.

## Usage
طريقة الاستخدام

### Prerequisites
متطلبات مسبقة
```bash
pip install requests beautifulsoup4
```

### Running the Scanner
تشغيل المسح:
```bash
python vulnerability_scanner.py
```

or

or
```bash
python scanner.py http://your-target-url.com
```

### Educational Use Cases
حالات الاستخدام التعليمي:
- Learning about XSS vulnerability mechanisms - تعلم آليات ثغرات XSS
- Understanding form-based XSS testing - فهم اختبار XSS القائم على النماذج
- Studying URL parameter reflection - دراسة عكس معايير URL
- Exploring web security concepts in controlled environments - استكشاف مفاهيم أمان الويب في بيئات محكمة

## Repository Structure
هيكل المستودع:
```
xss-scanner-educational/
├── scanner.py              # Enhanced XSS Scanner Module
├── vulnerability_scanner.py # Complete Scanner Script
├── README.md               # This file
├── .gitignore              # Git ignore rules
├── LICENSE                 # MIT License
└── requirements.txt        # Dependencies
```

## License
الترخيص
This project is licensed under the **MIT License** - see the LICENSE file for details. مرخص تحت ترخيص **MIT License** - راجع ملف LICENSE للحصول على التفاصيل.

## Educational Notice
تنبيه تعليمي
This tool is designed for learning about web security concepts. Always:
- Obtain proper authorization before testing any system - احصل على التصريح المناسب قبل اختبار أي System
- Report findings responsibly to the appropriate parties - أبلغ النتائج بشكل مسؤول للأطراف المناسبة
- Practice in legal, authorized environments only - مارس فقط في بيئات قانونية ومصرح بها
- Focus on understanding vulnerabilities, not exploiting them maliciously - ركز على فهم الثغرات، وليس استغلالها بشكل خبيث

## Contact
للاستفسارات حول هذا الأداة educational، يرجى الرجوع إلى التوثيق أعلاه والتأكد من الامتثال لجميع القوانين واللوائح التطبيقية.