# Aether Quant Platform

Institutional-grade, multi-thread quantitative trading and portfolio management workstation.

## Overview
Aether Quant Platform consolidates fundamental SEC XBRL earnings quality auditing, options gamma (GEX) analytics, 30-thread parallel setup scanning (15 momentum setups), vector-event backtesting with 5-stage ratchet trailing stops, and dual-AI agentic debate (Gemini 3.6 Flash + DeepSeek-R1 Cross-Verification Engine).

## Directory Structure
- `core/data/`: Central DataHub, Token-Bucket Rate Limiter, 3-Tier Caching Core.
- `core/db/`: Unified SQLite database manager (`aether_quant.db`).
- `core/analytics/`: The 4 Engines (SEC Financial Audit, Options GEX, Stockbee Scanner, Quant Backtester).
- `core/ai/`: Agentic debate engine (LangGraph Bull/Bear + DeepSeek Cross-Check Verifier).
- `docs/skills/`: The 20-Skill Institutional Investment & Trading Playbook ("AI Berkshire Framework").
- `server/`: FastAPI server providing REST endpoints & WebSocket metric streams.
- `ui/`: High-density single-page web workstation cockpit.

## Quick Start
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Setup environment variables
cp .env.example .env

# 3. Run FastAPI Engine
python -m server.main
```
