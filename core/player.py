class Player:
    def __init__(self):
        self.realm_index = 0          # 当前境界索引
        self.exp = 0                  # 当前修为
        self.lifespan = 100           # 当前寿元
        self.max_lifespan = 100       # 寿元上限
        self.items = {}               # 物品背包
        self.year = 1                 # 游戏内年份

    def add_exp(self, amount):
        self.exp += amount
        if self.exp < 0:
            self.exp = 0

    def add_item(self, name, count=1):
        self.items[name] = self.items.get(name, 0) + count

    def consume_lifespan(self, years):
        self.lifespan -= years
        return self.lifespan > 0

    def is_alive(self):
        return self.lifespan > 0