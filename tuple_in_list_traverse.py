def stock_prices(stocks):
    for item in stocks:
        print(item)
    return item
        

stocks = [('APPL',100), ('MSFT',230),('GOOG',400),('SHPY',120)]
res = stock_prices(stocks)
print(res)
