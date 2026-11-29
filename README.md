# 🤖 Smart Vacuum Cleaner Agent (AI Simulation & Web Dashboard)

A pure Python project implementing a classic **Simple Reflex Agent** from Artificial Intelligence, complete with an **integrated Movement Trajectory Graph** right alongside the room grid, live battery & performance telemetry, and Monte Carlo benchmarking.

---

## 📁 Project Structure

1. [`server.py`](file:///C:/Users/Mouleswaran/.gemini/antigravity/scratch/smart_vacuum_cleaner/server.py): Zero-dependency Python HTTP server that launches the web dashboard at `http://localhost:8080`.
2. [`index.html`](file:///C:/Users/Mouleswaran/.gemini/antigravity/scratch/smart_vacuum_cleaner/index.html): Professional web dashboard with side-by-side **Room Floor Matrix** and real-time **Movement Vector Graph**.
3. [`simulation_terminal.py`](file:///C:/Users/Mouleswaran/.gemini/antigravity/scratch/smart_vacuum_cleaner/simulation_terminal.py): Pure Python console simulation with formatted grid and battery constraints.
4. [`agent_benchmark.py`](file:///C:/Users/Mouleswaran/.gemini/antigravity/scratch/smart_vacuum_cleaner/agent_benchmark.py): Monte Carlo benchmark comparing Systematic Sweeping vs. Random Walk across 200 trials.

---

## 🚀 How to Run

### 🌐 Launch the HTTP Web Dashboard:
```powershell
python server.py
```
*Opens `http://localhost:8080` automatically in your default browser.*

### 📊 Run Terminal Simulation:
```powershell
python simulation_terminal.py
```

### 📈 Run Agent Benchmark:
```powershell
python agent_benchmark.py
```
