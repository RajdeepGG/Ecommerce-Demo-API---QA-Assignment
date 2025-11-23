class DB:
    def __init__(self):
        # products: id -> product dict
        self.products = {}
        # carts: user_id -> { product_id -> quantity }
        self.carts = {}
        # orders: order_id -> order dict
        self.orders = {}


# single global db instance
DB_INSTANCE = DB()