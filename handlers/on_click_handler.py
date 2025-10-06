class OnClickHandler:
    def __init__(self, model, view, successor=None):
        self.model = model
        self.view = view
        self.successor = successor

    def set_successor(self, successor):
        self.successor = successor
        return successor

    def handle(self, event, *args, **kwargs):
        if self.model.image is None:
            return
        x, y = event.x, event.y
        self.model.points.append([x, y])
        self.model.labels.append(self.model.current_label)
        color = "red" if self.model.current_label == 1 else "blue"
        self.view.draw_point(x, y, color)
        print(f"Ponto clicado: ({x},{y}) -> {'Objeto' if self.model.current_label == 1 else 'Fundo'}")

        if self.successor:
            return self.successor.handle(event, *args, **kwargs)
