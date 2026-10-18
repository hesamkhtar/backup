#!/usr/bin/env bash
set -e

echo "=== Restoring Hermes FC 27 Bot Configuration ==="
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

if [ -f scripts/manage_investments.py ]; then
    cp -v scripts/manage_investments.py "${TARGET_DIR}/scripts/manage_investments.py"
    chmod +x "${TARGET_DIR}/scripts/manage_investments.py"
fi

if [ -f data/ea_fc_investments.json ]; then
    cp -v data/ea_fc_investments.json "${TARGET_DIR}/data/ea_fc_investments.json"
fi

echo "=== Hermes FC 27 Bot Restored Successfully! ==="
