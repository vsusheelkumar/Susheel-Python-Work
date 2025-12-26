stock_prices = [('SPT',200), ('MSFT',1000),('SAMS',900),('AMZN',700),('GOOG',2000)]

for item in stock_prices:
    print(item)

for tickr,price in stock_prices:
    print(f"Ticker is {tickr} and price is {price}")