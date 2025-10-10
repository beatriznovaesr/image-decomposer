import numpy as np
import cv2
from sklearn.cluster import KMeans

class Elo_02:
    def __init__(self, model):
        self.model = model
        self.next = None

    def set_next(self, next_elo):
        self.next = next_elo

    def resize_max(self, image, max_width=800):
        h, w = image.shape[:2]
        if w > max_width:
            scale = max_width / w
            new_w, new_h = int(w * scale), int(h * scale)
            return cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_AREA)
        return image

    def run(self, data):
        if data.get("type") != "segment":
            if self.next:
                return self.next.run(data)
            return

        view = self.model.controller.view

        if self.model.image is None or len(self.model.points) < 2:
            view.show_warning("Aviso", "Clique em pelo menos 2 pontos (um objeto e um fundo).")
            return

        image = self.model.image
        h, w, c = image.shape
        reshaped_img = image.reshape((-1, 3))
        mask_labels = np.full((h * w,), -1)

        for (x, y), lbl in zip(self.model.points, self.model.labels):
            if 0 <= x < w and 0 <= y < h:
                mask_labels[y * w + x] = lbl

        known_idx = np.where(mask_labels != -1)[0]
        known_colors = reshaped_img[known_idx]
        labels = np.array(mask_labels[known_idx])

        obj_colors = known_colors[labels == 1]
        bg_colors = known_colors[labels == 0]
        initial_centers = np.array([np.mean(bg_colors, axis=0), np.mean(obj_colors, axis=0)])
        kmeans = KMeans(n_clusters=2, init=initial_centers, n_init=1, random_state=0)
        kmeans.fit(reshaped_img)

        # Prediz para a imagem inteira
        pred_labels = kmeans.predict(reshaped_img).reshape(h, w)
        
        # Atribui os clusters diretamente com base na inicialização
        cluster_for_bg = 0
        cluster_for_obj = 1

        obj_img = np.zeros_like(image)
        bg_img = np.zeros_like(image)

        obj_img[pred_labels == cluster_for_obj] = image[pred_labels == cluster_for_obj]
        bg_img[pred_labels == cluster_for_bg] = image[pred_labels == cluster_for_bg]

        obj_img_resized = self.resize_max(obj_img)
        bg_img_resized = self.resize_max(bg_img)

        cv2.imwrite("objeto.png", cv2.cvtColor(obj_img_resized, cv2.COLOR_RGB2BGR))
        cv2.imwrite("fundo.png", cv2.cvtColor(bg_img_resized, cv2.COLOR_RGB2BGR))

        view.show_message("Sucesso", "Imagens segmentadas salvas como objeto.png e fundo.png")

        self.model.obj_img = obj_img_resized
        self.model.bg_img = bg_img_resized

        if self.next:
            return self.next.run(data)