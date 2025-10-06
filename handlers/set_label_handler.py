class SetLabelHandler:
    def __init__(self, model, successor=None):
        self.model = model
        self.successor = successor

    def set_successor(self, successor):
        self.successor = successor
        return successor

    def handle(self, label, *args, **kwargs):
        self.model.current_label = label
        print(f"Label atual: {'Objeto' if label == 1 else 'Fundo'}")

        if self.successor:
            return self.successor.handle(label, *args, **kwargs)
