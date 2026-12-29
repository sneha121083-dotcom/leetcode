class BrowserHistory:
    def __init__(self, homepage: str):
        self.pages = [homepage]
        self.idx = self.end = 0

    def visit(self, url: str) -> None:
        self.idx += 1
        if self.idx < len(self.pages):
            self.pages[self.idx] = url
        else:
            self.pages.append(url)
        self.end = self.idx

    def back(self, steps: int) -> str:
        self.idx = max(0, self.idx - steps)
        return self.pages[self.idx]

    def forward(self, steps: int) -> str:
        self.idx = min(self.end, self.idx + steps)
        return self.pages[self.idx]
