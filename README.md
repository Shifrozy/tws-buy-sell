# TWS Buy Signal Bot

A simple Python bot that connects to **Interactive Brokers Trader Workstation (TWS)** using the [ib_insync](https://github.com/erdewit/ib_insync) library, streams live/delayed price data, and generates **buy signals** in the terminal based on a basic strategy.

---

## ⚡ Features
- Connects to IBKR’s TWS or IB Gateway.  
- Fetches data for any tradeable instrument (Stocks, Forex, Futures, Indexes).  
- Implements a simple **moving-average crossover rule** to print buy signals.  
- Works with real-time data (if subscribed) or free delayed data (when available).  
- Lightweight starting point for building more advanced algorithmic trading bots.  

---

## 📦 Requirements
- Interactive Brokers account (Paper or Live).  
- TWS or IB Gateway running and API enabled.  
- Python 3.9+  
- [`ib_insync`](https://pypi.org/project/ib-insync/)  

Install dependencies:

```bash
pip install ib-insync