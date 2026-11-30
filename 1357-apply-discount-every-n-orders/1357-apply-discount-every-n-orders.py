class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.dis_freq = n #Discount Freq
        self.discount = discount
        self.product_price_map = dict(zip(products,prices))
        self.memo_num = 0

    def new_memo(self):
        self.memo_num += 1
    
    def is_discount(self):
        return not self.memo_num % self.dis_freq
    


    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.new_memo()
        bill = sum(self.product_price_map[p]*a for p,a in zip(product,amount))
        if self.is_discount():
            bill -= bill * self.discount / 100
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)