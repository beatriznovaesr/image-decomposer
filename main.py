import tkinter as tk
from model import ImageModel
from view import ImageView
from controller import ImageController


if __name__ == "__main__":
    root = tk.Tk()
    model = ImageModel()
    view = None  # inicial temporário

    controller = ImageController(model, None)
    view = ImageView(root, controller)
    controller.view = view

    # atualizar os handlers para usarem a view correta
    controller.load_handler.view = view
    controller.on_click_handler.view = view
    controller.segment_handler.view = view

    root.mainloop()

