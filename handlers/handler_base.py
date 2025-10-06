class Handler:
    def __init__(self, successor=None):
        self.successor = successor

    def set_successor(self, successor):
        self.successor = successor
        return successor  # permite encadear .set_successor()

    def handle(self, *args, **kwargs):
        if self.successor:
            return self.successor.handle(*args, **kwargs)
