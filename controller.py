from handlers.load_image_handler import LoadImageHandler
from handlers.set_label_handler import SetLabelHandler
from handlers.on_click_handler import OnClickHandler
from handlers.segment_image_handler import SegmentImageHandler


class ImageController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Criando cadeia de elos
        self.load_handler = LoadImageHandler(model, view)
        self.set_label_handler = SetLabelHandler(model)
        self.on_click_handler = OnClickHandler(model, view)
        self.segment_handler = SegmentImageHandler(model, view)

    def load_image(self):
        self.load_handler.handle()

    def set_label(self, label):
        self.set_label_handler.handle(label)

    def on_click(self, event):
        self.on_click_handler.handle(event)

    def segment_image(self):
        self.segment_handler.handle()
