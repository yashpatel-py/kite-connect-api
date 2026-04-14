# Import our helper — handles token loading and auth (see Video 2)
from kite_auth import get_kite

# Get authenticated kite instance — no login needed, reads saved token
kite = get_kite()

# --- LTP (Last Traded Price) — lightest call, just the price ---
ltp = kite.ltp(["NSE:RELIANCE", "NSE:TCS", "NSE:HDFCBANK"])

# Loop through results and print each instrument's last traded price
for sym, d in ltp.items():
    print(f"{sym}: {d['last_price']}")

# --- OHLC (Open, High, Low, Close) — includes daily range + LTP ---
ohlc = kite.ohlc('NSE:RELIANCE')

# Access the nested 'ohlc' dict inside the instrument's data
print(ohlc['NSE:RELIANCE']['ohlc'])

# --- Full Quote — everything: OHLC, volume, depth, change, average price ---
quote = kite.quote('NSE:RELIANCE')
q = quote['NSE:RELIANCE']

# Calculate change manually — don't use net_change, it's unreliable
change = q['last_price'] - q['ohlc']['close']
print(f"LTP: {q['last_price']}, Vol: {q['volume']}, Chnage: {change:+.1f}")

# --- Practical: Watchlist with live prices and daily change ---
watchlist = ["NSE:RELIANCE", "NSE:TCS", "NSE:HDFCBANK"]

# Fetch full quotes for all 5 stocks in one API call (efficient, saves rate limits)
quotes = kite.quote(watchlist)

# Print header row with column alignment using f-string formatting
print(f"{'Symbol':<20} {'LTP':>10} {'Change':>10} {'Chnage%':>10}")

# Loop through each stock's quote data
for symbol, q in quotes.items():
    # Previous day's closing price — used to calculate change
    close = q['ohlc']['close']
    
    # Calculate change manually — don't use net_change, it's unreliable and often returns 0
    change = q['last_price'] - close
    
    # Calculate percentage change, handle division by zero if close is 0
    ptc = round(change/close*100, 2) if close else 0
    
    # Add "+" prefix for positive values to match stock ticker format
    arrow = "+" if change >= 0 else ""
    
    # Extract just the stock name from "NSE:RELIANCE" format
    name = symbol.split(':')[1]
    
    # Print formatted row — <20 left-aligns, >10 right-aligns, .1f for 1 decimal
    print(f"{name:<20} {q['last_price']:>10} {arrow}{change:>9.1f} {arrow}{ptc:>9}%")