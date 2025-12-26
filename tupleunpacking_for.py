stock_price = [('APPL',200), ('MSFT',400),('GOOG',440)]

for item in stock_price:
    print(item)    # o/p: ('APPL', 200) ('MSFT', 400) ('GOOG', 440)

for ticker,price in stock_price:
    print(ticker)
    print(price*0.1) # 10% increase of price