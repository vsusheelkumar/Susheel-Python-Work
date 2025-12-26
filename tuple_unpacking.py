def stock_prices(stocks):
    for st,price in stocks:
        #print(item)
        print(f"Stock price for 10 stock units are: {price*10}")

stocks = [('APPL',100), ('MSFT',230),('GOOG',400),('SHPY',120)]
res = stock_prices(stocks)
print(res)
