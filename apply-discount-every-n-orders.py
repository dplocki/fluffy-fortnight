class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.customer = 0
        self.prices = dict()
        self.discount = discount
        for product, price in zip(products, prices):
            self.prices[product] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer += 1

        total = sum(self.prices[p] * a for p, a in zip(product, amount))

        if self.customer % self.n != 0:
            return total

        return total * ((100 - self.discount) / 100)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
