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
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)