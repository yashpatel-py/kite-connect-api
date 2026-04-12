from kite_auth import get_kite

kite = get_kite()

profile = kite.profile()
print(f"Welcome, {profile['user_name']}")