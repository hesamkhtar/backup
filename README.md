# Hermes Agent - FC 27 Bot & Trading Knowledge Backup

این مخزن شامل تمام تجربیات، اسکیل‌ها، داده‌ها، حافظه‌ها و اتوماسیون ربات همه‌کاره FC 27 در پلتفرم PlayStation است.

## 📦 محتویات بک‌آپ:
- `skills/gaming/ea-fc-trading/SKILL.md`: اسکیل جامع تریدینگ، اینوست، رصد فوت‌بین و تحلیل چارت.
- `memories/USER.md` و `memories/MEMORY.md`: حافظه بلندمدت هرمس، سبک کاربری و اصول تمایز لیک واقعی از حدس.
- `scripts/manage_investments.py`: موتور پورتفولیو و رهگیری سیگنال‌ها و کارنامه هفتگی.
- `data/ea_fc_investments.json`: دیتابیس سیگنال‌ها و نرخ سود/زیان.
- `cron/jobs.json`: تنظیمات جاب‌های خودکار تلگرام (دیده‌بان ۲ ساعته، گزارش شبانه ساعت ۲۰:۳۰، مارکی چهارشنبه‌ها، کارنامه دوشنبه‌ها).
- `restore.sh`: اسکریپت بازیابی سریع با یک کلیک.

## 🚀 نحوه بازیابی در هرمس جدید:
کافیست در هر سرور یا هرمس جدید این دستور را اجرا کنید یا لینک این ریپو را به هرمس بدهید:
```bash
git clone https://github.com/hesamkhtar/backup.git /tmp/hermes_backup
cd /tmp/hermes_backup
./restore.sh
```

---
*آخرین به‌روزرسانی خودکار: 2026-10-18 08:11:37 UTC*
