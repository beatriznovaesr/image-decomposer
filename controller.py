class ImageController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def process_image(self, action, event=None):
        self.model.start({"type": "process", "action": action, "event": event, "view": self.view})
 
    def segment_image(self):
        self.model.start({"type": "segment", "view": self.view})
        
    def refine_image(self):
        self.model.start({"type": "process_and_refine", "view": self.view})

    def load_image(self):
        self.process_image("load")

    def set_label(self, label):
        self.model.current_label = label
        print(f"Label atual: {'Objeto' if label == 1 else 'Fundo'}")

    def on_click(self, event):
        self.process_image("click", event)
