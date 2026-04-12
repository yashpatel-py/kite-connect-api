from kiteconnect import KiteConnect
from dotenv import load_dotenv
import os

load_dotenv()

kite = KiteConnect(api_key=os.getenv("KITE_API_KEY"))

# Step 1 - Generate login url
print("Login here: ", kite.login_url())

# Step 2 - Get request token from the redirect url after login
request_token = input("Paste your request token here: ")

# Step 3 - Generate session and set access token
data = kite.generate_session(
    request_token,
    api_secret=os.getenv("KITE_API_SECRET")
)

kite.set_access_token(data["access_token"])
print("Authentication Success!!")

# Fetch profile data
profile = kite.profile()
print(f"\nWelcome {profile["user_name"]}")
# print(f"User ID: {profile["user_id"]}")
# print(f"Email: {profile["email"]}")
# print(f"Broker: {profile["broker"]}")

# Fetch Holdings
holdings = kite.holdings()
print(f"You have {len(holdings)} stocks in your account")

for stock in holdings:
    print(f"{stock['tradingsymbol']}: {stock['quantity']} shares")

margin = kite.margins()
equity = margin['equity']

print(f"Equity balance is Rs.{equity['available']['live_balance']:,.2f}")