from kite_auth import get_kite
from kiteconnect import exceptions

kite = get_kite()

ltp = kite.ltp("NSE:TATAGOLD")
current_price = ltp["NSE:TATAGOLD"]["last_price"]
print(f"Current price for TATAGOLD is Rs.{current_price}")

try:
    # buy_order_id = kite.place_order(
    #     variety=kite.VARIETY_REGULAR,
    #     exchange=kite.EXCHANGE_NSE,
    #     tradingsymbol="TATAGOLD",
    #     transaction_type=kite.TRANSACTION_TYPE_BUY,
    #     quantity=50,
    #     product=kite.PRODUCT_CNC,
    #     order_type=kite.ORDER_TYPE_LIMIT,
    #     price=round(current_price*1.01, 2)
    # )
    # print(f"Buy order placed! ID: {buy_order_id}")
    
    # sell_order_id = kite.place_order(
    #     variety=kite.VARIETY_REGULAR,
    #     exchange=kite.EXCHANGE_NSE,
    #     tradingsymbol="TATAGOLD",
    #     transaction_type=kite.TRANSACTION_TYPE_SELL,
    #     quantity=1,
    #     product=kite.PRODUCT_CNC,
    #     order_type=kite.ORDER_TYPE_LIMIT,
    #     price=round(current_price*0.99, 2)
    # )
    # print(f"Sell order placed! ID: {sell_order_id}")
    
    # sl_order_id = kite.place_order(
    #     variety=kite.VARIETY_REGULAR,
    #     exchange=kite.EXCHANGE_NSE,
    #     tradingsymbol="TATAGOLD",
    #     transaction_type=kite.TRANSACTION_TYPE_SELL,
    #     quantity=1,
    #     product=kite.PRODUCT_CNC,
    #     order_type=kite.ORDER_TYPE_SL,
    #     trigger_price=round(current_price*0.97, 2),
    #     price=round(current_price*0.96, 2)
    # )
    # print(f"Stop-Loss set at Rs.{round(current_price*0.97,2)}! ID: {sl_order_id}")
    
    intraday_order_id = kite.place_order(
        variety=kite.VARIETY_REGULAR,
        exchange=kite.EXCHANGE_NSE,
        tradingsymbol="TATAGOLD",
        transaction_type=kite.TRANSACTION_TYPE_BUY,
        quantity=10,
        product=kite.PRODUCT_MIS,
        order_type=kite.ORDER_TYPE_LIMIT,
        price=round(current_price*1.01, 2)
    )
    print(f"Intraday order placed! ID: {intraday_order_id}")
    
    
except exceptions.InputException as e:
    print(f"Invalid input: {e}")
    
except exceptions.OrderException as e:
    print(f"Order failed: {e}")
    
except Exception as e:
    print(f"Unexpected error: {e}")