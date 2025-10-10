import cv2
import numpy as np

class Elo_03:
    def __init__(self, model):
        self.model = model
        self.next = None

    def set_next(self, next_elo):
        self.next = next_elo

    def run(self, data):
        if data.get("type") != "process_and_refine":
            if self.next:
                return self.next.run(data)
            return
            
        view = data.get("view")
        
        if self.model.obj_img is None:
            view.show_warning("Aviso", "Execute a segmentação primeiro.")
            return
        obj_img = self.model.obj_img

        gray = cv2.cvtColor(obj_img, cv2.COLOR_RGB2GRAY)
        ret, mask = cv2.threshold(gray, 1, 255, cv2.THRESH_BINARY)
        kernel = np.ones((5,5), np.uint8)

        dilated_mask = cv2.dilate(mask, kernel, iterations=4)
        obj_img_dilated = cv2.bitwise_and(obj_img, obj_img, mask=dilated_mask)
        cv2.imwrite("objeto_dilatado.png", cv2.cvtColor(obj_img_dilated, cv2.COLOR_RGB2BGR))

        eroded_mask = cv2.erode(mask, kernel, iterations=1)
        obj_img_erodido = cv2.bitwise_and(obj_img, obj_img, mask=eroded_mask)
        cv2.imwrite("objeto_erodido.png", cv2.cvtColor(obj_img_erodido, cv2.COLOR_RGB2BGR))

        view.show_message("Sucesso", "Imagens salvas como objeto_erodido.png e objeto_dilatado.png")

        if self.next:
            return self.next.run(data)
