from tkinter import filedialog
from PIL import Image, ImageTk
import cv2


class LoadImageHandler:
    def __init__(self, model, view=None, successor=None):
        self.model = model
        self.view = view
        self.successor = successor
        self.max_width = 800   # largura máxima na tela
        self.max_height = 600  # altura máxima na tela

    def set_successor(self, successor):
        self.successor = successor
        return successor

    def handle(self, *args, **kwargs):
        file_path = filedialog.askopenfilename(filetypes=[("Imagens", "*.png *.jpg *.jpeg")])
        if not file_path:
            return
        self.model.image = cv2.imread(file_path)
        self.model.image = cv2.cvtColor(self.model.image, cv2.COLOR_BGR2RGB)

        # --- redimensionamento para caber no máximo ---
        h, w, _ = self.model.image.shape
        scale = min(self.max_width / w, self.max_height / h, 1.0)  # nunca aumenta, só reduz
        new_w, new_h = int(w * scale), int(h * scale)

        resized = cv2.resize(self.model.image, (new_w, new_h), interpolation=cv2.INTER_AREA)

        pil_img = Image.fromarray(resized)
        self.model.display_image = ImageTk.PhotoImage(pil_img)

        self.view.update_canvas(self.model.display_image)
        self.model.points.clear()
        self.model.labels.clear()

        if self.successor:
            return self.successor.handle(*args, **kwargs)
