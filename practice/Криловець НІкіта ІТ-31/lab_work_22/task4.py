def __gt__(self, budget):
    if not isinstance(budget, Money):
        return NotImplemented

    return self.total() > budget