import numpy as np
import cv2
from sklearn.cluster import KMeans


class SegmentImageHandler:
    def __init__(self, model, view, successor=None):
        self.model = model
        self.view = view
        self.successor = successor

    def set_successor(self, successor):
        self.successor = successor
        return successor

    def resize_max(self, image, max_width=800):
        """Redimensiona a imagem para largura máxima, mantendo proporção."""
        h, w = image.shape[:2]
        if w > max_width:
            scale = max_width / w
            new_w = int(w * scale)
            new_h = int(h * scale)
            return cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_AREA)
        return image

    def handle(self, *args, **kwargs):
        if self.model.image is None or len(self.model.points) < 2:
            self.view.show_warning("Aviso", "Clique em pelo menos 2 pontos (um objeto e um fundo).")
            return

        h, w, c = self.model.image.shape
        reshaped_img = self.model.image.reshape((-1, 3))

        # Cria máscara com os labels do usuário (objeto=1, fundo=0)
        mask_labels = np.full((h*w,), -1)
        for (x, y), lbl in zip(self.model.points, self.model.labels):
            mask_labels[y*w + x] = lbl

        known_idx = np.where(mask_labels != -1)[0]
        known_colors = reshaped_img[known_idx]
        user_labels = np.array(mask_labels[known_idx])

        # Treina o KMeans com 2 clusters
        kmeans = KMeans(n_clusters=2, random_state=0)
        kmeans.fit(known_colors)

        # Prediz para a imagem inteira
        pred_labels = kmeans.predict(reshaped_img).reshape(h, w)

        # Prediz para os pontos marcados e usa votação
        pred_known = kmeans.predict(known_colors)

        obj_votes = np.bincount(pred_known[user_labels == 1], minlength=2)
        bg_votes = np.bincount(pred_known[user_labels == 0], minlength=2)

        cluster_for_obj = np.argmax(obj_votes)
        cluster_for_bg = np.argmax(bg_votes)

        # Garante que não sejam iguais
        if cluster_for_obj == cluster_for_bg:
            cluster_for_bg = 1 - cluster_for_obj

        # Cria imagens segmentadas
        obj_img = np.zeros_like(self.model.image)
        bg_img = np.zeros_like(self.model.image)

        obj_img[pred_labels == cluster_for_obj] = self.model.image[pred_labels == cluster_for_obj]
        bg_img[pred_labels == cluster_for_bg] = self.model.image[pred_labels == cluster_for_bg]

        # Redimensiona antes de salvar
        obj_img_resized = self.resize_max(obj_img)
        bg_img_resized = self.resize_max(bg_img)

        # Salva os arquivos
        cv2.imwrite("objeto.png", cv2.cvtColor(bg_img_resized, cv2.COLOR_RGB2BGR))
        cv2.imwrite("fundo.png", cv2.cvtColor(obj_img_resized, cv2.COLOR_RGB2BGR))

        self.view.show_message("Sucesso", "Imagens segmentadas salvas como objeto.png e fundo.png")

        if self.successor:
            return self.successor.handle(*args, **kwargs)
