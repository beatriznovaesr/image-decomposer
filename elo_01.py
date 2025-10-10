from tkinter import filedialog
from PIL import Image, ImageTk
import cv2


class Elo_01:
    def __init__(self, model):
        self.model = model
        self.next = None

    def set_next(self, next_elo):
        self.next = next_elo

    def run(self, data):
        if data.get("type") == "process":
            action = data.get("action")
            view = data.get("view")

            if action == "load":
                file_path = filedialog.askopenfilename(filetypes=[("Imagens", "*.png *.jpg *.jpeg")])
                if not file_path:
                    return

                img = cv2.imread(file_path)
                img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                h, w, _ = img.shape

                max_w, max_h = 800, 600
                scale = min(max_w / w, max_h / h, 1.0)
                new_w, new_h = int(w * scale), int(h * scale)

                resized = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
                self.model.image = resized

                pil_img = Image.fromarray(resized)
                self.model.display_image = ImageTk.PhotoImage(pil_img)

                view.update_canvas(self.model.display_image)
                self.model.points.clear()
                self.model.labels.clear()

            elif action == "click":
                event = data.get("event")
                if self.model.image is None:
                    return
                x, y = event.x, event.y
                self.model.points.append((x, y))
                self.model.labels.append(self.model.current_label)
                color = "red" if self.model.current_label == 1 else "blue"
                data["view"].draw_point(x, y, color)
                print(f"Ponto ({x},{y}) -> {'Objeto' if self.model.current_label == 1 else 'Fundo'}")

        if self.next:
            return self.next.run(data)
