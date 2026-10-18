#!/usr/bin/env bash
set -e

echo "=== Restoring Hermes FC 27 Bot Knowledge, Skills & Automations ==="
TARGET_DIR="${HOME}/.hermes"

mkdir -p "${TARGET_DIR}/skills/gaming/ea-fc-trading"
mkdir -p "${TARGET_DIR}/memories"
mkdir -p "${TARGET_DIR}/scripts"
mkdir -p "${TARGET_DIR}/data"
mkdir -p "${TARGET_DIR}/cron"

if [ -f skills/gaming/ea-fc-trading/SKILL.md ]; then
    cp -v skills/gaming/ea-fc-trading/SKILL.md "${TARGET_DIR}/skills/gaming/ea-fc-trading/SKILL.md"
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
