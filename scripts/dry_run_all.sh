#!/bin/bash
# Test all agents in dry-run mode
# Usage: bash scripts/dry_run_all.sh

set -e
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"

echo "⚡ VOLT — FocusFlow Agent Dry Run"
echo "=================================="
echo ""

echo "▶ SCOUT (market research)..."
python3 agents/scout/run_scout.py --dry-run
echo ""

echo "▶ PULSE (analytics digest)..."
python3 agents/pulse/run_pulse.py --dry-run
echo ""

echo "=================================="
echo "✅ All dry runs complete. Check output above for errors."
echo "If everything looks good, run agents live or set up cron (see SETUP-GUIDE.md Step 10)."
