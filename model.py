class ImageModel:
    def __init__(self):
        self.image = None
        self.display_image = None
        self.points = []
        self.labels = []
        self.current_label = 1  # 1=objeto, 0=fundo
