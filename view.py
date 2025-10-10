import tkinter as tk
from tkinter import messagebox


class ImageView:
    def __init__(self, root, controller):
        self.controller = controller
        self.root = root
        self.root.title("Segmentação Objeto x Fundo")
        self.canvas = tk.Canvas(root)
        self.canvas.pack()

        btn_load = tk.Button(root, text="Carregar Imagem", command=self.controller.load_image)
        btn_load.pack()

        btn_obj = tk.Button(root, text="Selecionar Objeto", command=lambda: self.controller.set_label(1))
        btn_obj.pack(side=tk.LEFT)

        btn_bg = tk.Button(root, text="Selecionar Fundo", command=lambda: self.controller.set_label(0))
        btn_bg.pack(side=tk.LEFT)

        btn_segment = tk.Button(root, text="Segmentar Imagem", command=self.controller.segment_image)
        btn_segment.pack(side=tk.LEFT)
        
        btn_refine = tk.Button(root, text="Refinar Imagem", command=self.controller.refine_image)
        btn_refine.pack(side=tk.LEFT)

        self.canvas.bind("<Button-1>", self.controller.on_click)

    def update_canvas(self, display_image):
        self.canvas.config(width=display_image.width(), height=display_image.height())
        self.canvas.create_image(0, 0, anchor=tk.NW, image=display_image)

    def draw_point(self, x, y, color):
        self.canvas.create_oval(x-3, y-3, x+3, y+3, fill=color, outline=color)

    def show_message(self, title, msg):
        messagebox.showinfo(title, msg)

    def show_warning(self, title, msg):
        messagebox.showwarning(title, msg)