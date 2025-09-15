from ib_insync import *
import collections

# Connect to TWS
ib = IB()
ib.connect("127.0.0.1", 7497, clientId=1)

# Ask IB to give us delayed market data if real-time not available
ib.reqMarketDataType(3)

# Choose your contract (example: EURUSD Forex)
contract = Forex('EURUSD')

# Request market data stream
ticker = ib.reqMktData(contract, snapshot=False)

# Keep a rolling window of last N prices for a moving average
window = 5
prices = collections.deque(maxlen=window)

def check_signal():
    if ticker.last and ticker.last > 0:  # valid price arrived
        prices.append(ticker.last)

        if len(prices) == window:
            avg = sum(prices) / window
            current = prices[-1]

            if current > avg:
                print(f"📈 BUY SIGNAL on {contract.localSymbol}! Last={current:.5f}, MA={avg:.5f}")
            else:
                print(f"⏳ No Buy: Last={current:.5f}, MA={avg:.5f}")

# Run event loop to stream live ticks
while True:
    ib.sleep(2)   # check every 2 seconds
    check_signal()