def average_price(prices):
    if len(prices) > 0:
        return sum(prices)/len(prices)
    else:
        raise ValueError("List is empty")