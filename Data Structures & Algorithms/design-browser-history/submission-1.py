class BrowserHistory:

    def __init__(self, homepage: str):
        self.bck = []
        self.frward = []
        self.curr = homepage

    def visit(self, url: str) -> None:
        self.frward = []
        self.bck.append(self.curr)
        self.curr = url
        
    def back(self, steps: int) -> str:
        idx = 0
        while self.bck and idx < steps:
            self.frward.append(self.curr)
            self.curr = self.bck.pop()
            idx += 1
        return self.curr

    def forward(self, steps: int) -> str:
        idx = 0
        while self.frward and idx < steps:
            self.bck.append(self.curr)
            self.curr = self.frward.pop()
            idx += 1
        return self.curr

"""
class BrowserHistory:

    def __init__(self, homepage: str):
        self.history = [homepage]
        self.cur = 0
        self.n = 1

    def visit(self, url: str) -> None:
        self.cur += 1
        if self.cur == len(self.history):
            self.history.append(url)
            self.n += 1
        else:
            self.history[self.cur] = url
            self.n = self.cur + 1

    def back(self, steps: int) -> str:
        self.cur = max(0, self.cur - steps)
        return self.history[self.cur]

    def forward(self, steps: int) -> str:
        self.cur = min(self.n - 1, self.cur + steps)
        return self.history[self.cur]
"""


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)