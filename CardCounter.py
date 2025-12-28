class CardCounter:
    def __init__(self) -> None:
        self.reset()

    def reset(self):
        self.total_cards: dict = {
            "0":1
        }
        special_cards: dict = {
            "f3":3,
            "2c":2,
            "+x":5,
            "x2":1,
            "fr":3,
        }
        for i in range(12):
            self.total_cards[f"{i+1}"]=i+1
        self.total_cards.update(special_cards)
        self.remaining_cards = self.total_cards.copy()
        self.prev = self.remaining_cards.copy()
        self.probs = {}
        self.max = 0
        for v in self.remaining_cards.values():
            self.max += v
        self.total = self.max
        for k in self.remaining_cards:
            self.probs[k] = self.remaining_cards[k]/self.total

    def shuffle(self):
        self.reset()

    def play_card(self, card):
        if self.remaining_cards[card] <= 0:
            return
        self.prev = self.remaining_cards.copy()
        self.remaining_cards[card] -= 1
        self.total -= 1
        if self.total == 0:
            self.shuffle()
            return
        for k in self.remaining_cards:
            self.probs[k] = self.remaining_cards[k]/self.total
        
    def undo(self):
        if self.total == self.max:
            return
        if self.remaining_cards == self.prev:
            return
        self.remaining_cards = self.prev.copy()
        self.total += 1
        for k in self.remaining_cards:
            self.probs[k] = self.remaining_cards[k]/self.total
    
    def prob(self, card):
        return self.remaining_cards[card] / self.total