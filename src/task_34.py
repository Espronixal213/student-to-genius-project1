class Tool:
    def __init__(self, name, width, height, bonus_text):
        self.name = name
        self.width = width
        self.height = height
        self.bonus_text = bonus_text

    def use(self):
        return f"🛠️ Использован предмет «{self.name}»: {self.bonus_text}"

class Inventory:
    def __init__(self, rows=4, cols=6):
        self.rows = rows
        self.cols = cols
        self.grid = [[None for _ in range(cols)] for _ in range(rows)]
        self.items = []

    def _can_place(self, r, c, w, h):
        if r + h > self.rows or c + w > self.cols:
            return False
        for i in range(r, r + h):
            for j in range(c, c + w):
                if self.grid[i][j] is not None:
                    return False
        return True

    def add_item(self, tool):
        for r in range(self.rows):
            for c in range(self.cols):
                if self._can_place(r, c, tool.width, tool.height):
                    for i in range(r, r + tool.height):
                        for j in range(c, c + tool.width):
                            self.grid[i][j] = tool.name
                    self.items.append((tool, r, c))
                    print(f"🎒 Добавлен «{tool.name}» ({tool.width}x{tool.height}) на позицию ({r}, {c})")
                    return True
        print(f"❌ Нет места в инвентаре для «{tool.name}»")
        return False

    def remove_item(self, tool_name):
        self.items = [it for it in self.items if it[0].name != tool_name]
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == tool_name:
                    self.grid[r][c] = None
        print(f"🗑️ Предмет «{tool_name}» удален из инвентаря")

    def use_item(self, tool_name):
        for tool, _, _ in self.items:
            if tool.name == tool_name:
                print(tool.use())
                return
        print(f"⚠️ Предмет «{tool_name}» не найден")

inventory = Inventory(rows=4, cols=6)
inventory.add_item(Tool("Ноутбук", 3, 2, "+30% к скорости программирования"))
inventory.add_item(Tool("Книга", 1, 2, "+2 к интеллекту"))
inventory.add_item(Tool("Доступ в интернет", 2, 1, "Открывает поиск информации"))
inventory.add_item(Tool("Кофе", 1, 1, "Снимает усталость"))
inventory.use_item("Ноутбук")
