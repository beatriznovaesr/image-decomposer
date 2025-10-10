import tkinter as tk
from model import Model
from controller import ImageController
from view import ImageView


if __name__ == "__main__":
    root = tk.Tk()
    model = Model()
    controller = ImageController(model, None)
    view = ImageView(root, controller)
    controller.view = view
    model.set_controller(controller)

    root.mainloop()

