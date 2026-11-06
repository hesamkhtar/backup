#!/usr/bin/env python3
import os
import shutil
import subprocess
from datetime import datetime

REPO_DIR = "/root/backup_repo"
HERMES_DIR = "/root/.hermes"

def run_cmd(cmd, cwd=REPO_DIR):
    res = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)
    return res.returncode, res.stdout, res.stderr

def sync_backup():
    # Only backup workflows, skills, scripts, memories, and automation configurations
    # Do NOT backup ephemeral trading signals or investment data files
    os.makedirs(f"{REPO_DIR}/skills/gaming/ea-fc-trading", exist_ok=True)
    os.makedirs(f"{REPO_DIR}/memories", exist_ok=True)
    os.makedirs(f"{REPO_DIR}/scripts", exist_ok=True)
    os.makedirs(f"{REPO_DIR}/cron", exist_ok=True)

    # 1. Copy Skills (FC 27 Trading Workflows, Rules, Playbook & Knowledge)
    src_gaming_skills = f"{HERMES_DIR}/skills/gaming"
    if os.path.exists(src_gaming_skills):
        for s_name in os.listdir(src_gaming_skills):
            s_path = os.path.join(src_gaming_skills, s_name)
            if os.path.isdir(s_path):
                dest_path = f"{REPO_DIR}/skills/gaming/{s_name}"
                if os.path.exists(dest_path):
                    shutil.rmtree(dest_path)
                shutil.copytree(s_path, dest_path)

    # 2. Copy Memories (Learned experiences, rules, user preferences)
    for f in ["USER.md", "MEMORY.md"]:
        src = f"{HERMES_DIR}/memories/{f}"
        if os.path.exists(src):
            shutil.copy2(src, f"{REPO_DIR}/memories/{f}")

    # 3. Copy Reusable Scripts & Tools
    for s in ["manage_investments.py", "render_futbin_card.py", "sync_github_backup.py"]:
        src_script = f"{HERMES_DIR}/scripts/{s}"
        if os.path.exists(src_script):
            shutil.copy2(src_script, f"{REPO_DIR}/scripts/{s}")

    # 4. Copy Cron Jobs template/schedules & Bot Configuration
    src_cron = f"{HERMES_DIR}/cron/jobs.json"
    if os.path.exists(src_cron):
        shutil.copy2(src_cron, f"{REPO_DIR}/cron/jobs.json")

    src_bot = f"{HERMES_DIR}/bot.json"
    if os.path.exists(src_bot):
        shutil.copy2(src_bot, f"{REPO_DIR}/bot.json")

    # Ensure no data directory exists in the repo
    data_dir = f"{REPO_DIR}/data"
    if os.path.exists(data_dir):
        shutil.rmtree(data_dir)

    # 5. Create restore.sh
    restore_sh = """#!/usr/bin/env bash
set -e

echo "=== Restoring Hermes FC 27 Bot Knowledge, Skills & Automations ==="
TARGET_DIR="${HOME}/.hermes"

mkdir -p "${TARGET_DIR}/skills/gaming"
mkdir -p "${TARGET_DIR}/memories"
mkdir -p "${TARGET_DIR}/scripts"
mkdir -p "${TARGET_DIR}/data"
mkdir -p "${TARGET_DIR}/cron"

if [ -d skills/gaming ]; then
    cp -rv skills/gaming/* "${TARGET_DIR}/skills/gaming/"
fi

if [ -f memories/USER.md ]; then
    cp -v memories/USER.md "${TARGET_DIR}/memories/USER.md"
fi

if [ -f memories/MEMORY.md ]; then
    cp -v memories/MEMORY.md "${TARGET_DIR}/memories/MEMORY.md"
fi

if [ -d scripts ]; then
    cp -rv scripts/* "${TARGET_DIR}/scripts/"
    chmod +x "${TARGET_DIR}/scripts/"*.py 2>/dev/null || true
fi

# Initialize clean investment data structure if not present
if [ ! -f "${TARGET_DIR}/data/ea_fc_investments.json" ]; then
    cat << 'EOF_DATA' > "${TARGET_DIR}/data/ea_fc_investments.json"
{
  "investments": [],
  "stats": {
    "total_signals": 0,
    "active": 0,
    "wins": 0,
    "losses": 0,
    "total_net_profit_coins": 0,
    "win_rate_percent": 0.0
  }
}
EOF_DATA
fi

echo "=== Hermes FC 27 Bot Skills & Knowledge Restored Successfully! ==="
"""
    with open(f"{REPO_DIR}/restore.sh", "w", encoding="utf-8") as f:
        f.write(restore_sh)
    os.chmod(f"{REPO_DIR}/restore.sh", 0o755)

    # 6. Create README.md
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    readme_md = f"""# Hermes Agent - FC 27 Knowledge & Skill Base

این مخزن اختصاصی شامل تمام مهارت‌ها، الگوهای تریدینگ، تجربیات آموخته‌شده و کدهای اتوماسیون ربات FC 27 است (سیگنال‌های معاملاتی موقت بک‌آپ گرفته نمی‌شوند).

## 📦 محتویات مخزن دانش:
- `skills/gaming/ea-fc-trading/SKILL.md`: اسکیل جامع روش‌های ترید، اینوست، رصد مارکت و تحلیل تکنیکال چارت.
- `memories/USER.md` و `memories/MEMORY.md`: قوانین سیستم، تنظیمات پلتفرم کنسول، نحوه فرمت خروجی و تفکیک لیک‌ها از حدسیات.
- `scripts/`: اسکریپت‌های تحلیلی، پورتفولیو ترکر و همگام‌ساز گیت‌هاب.
- `cron/jobs.json`: الگو و زمان‌بندی ربات‌های خودکار تلگرام.
- `restore.sh`: اسکریپت نصب و بازگردانی فوری در هر هرمس جدید.

## 🚀 نحوه بازیابی در هرمس جدید:
در هر محیط جدید هرمس:
```bash
git clone https://github.com/hesamkhtar/backup.git /tmp/hermes_backup
cd /tmp/hermes_backup
./restore.sh
```

---
*آخرین به‌روزرسانی خودکار دانش: {now_str}*
"""
    with open(f"{REPO_DIR}/README.md", "w", encoding="utf-8") as f:
        f.write(readme_md)

    # 7. Git Add, Commit, and Push
    run_cmd("git branch -M main")
    run_cmd("git add -A")
    code, out, _ = run_cmd("git status --porcelain")
    if not out.strip():
        print("No changes to commit. Knowledge backup is up to date.")
        return True

    run_cmd(f'git commit -m "Knowledge & Skills update: {now_str}"')
    code, out, err = run_cmd("git push -u origin main")
    if code == 0:
        print(f"Knowledge backup successfully pushed to GitHub at {now_str}")
        return True
    else:
        print(f"Git push failed: {err}")
        return False

if __name__ == "__main__":
    sync_backup()
