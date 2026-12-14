class Side:
    BUY = "BUY"
    SELL = "SELL"


class Order:
    def __init__(self, order_id: str, side: str, price: float, quantity: float):
        self.order_id = order_id
        self.side = side
        self.price = price
        self.quantity = quantity

    def __repr__(self):
        return f"Order(order_id={self.order_id}, side={self.side}, price={self.price}, quantity={self.quantity})"


class Trade:
    def __init__(self, trade_id: str, buy_order: Order, sell_order: Order, price: float, quantity: float):
        self.trade_id = trade_id
        self.buy_order = buy_order
        self.sell_order = sell_order
        self.price = price
        self.quantity = quantity

    def __repr__(self):
        return f"Trade(trade_id={self.trade_id}, buy_order={self.buy_order}, sell_order={self.sell_order}, price={self.price}, quantity={self.quantity})"
