from elo_01 import Elo_01
from elo_02 import Elo_02
from elo_03 import Elo_03


class Model:
    def __init__(self):
        self.controller = None

        self.image = None
        self.display_image = None
        self.points = []
        self.labels = []
        self.current_label = 0  
        self.obj_img = None
        self.bg_img = None

        # Criação da corrente de responsabilidades
        self.e0 = Elo_01(self)
        self.e1 = Elo_02(self)
        self.e2 = Elo_03(self)

        # Ligação dos elos
        self.e0.set_next(self.e1)
        self.e1.set_next(self.e2)

    def set_controller(self, controller):
        self.controller = controller

    # Inicia a corrente de execução
    def start(self, data):
        return self.e0.run(data)

    def set_result(self, result):
        self.controller.set_view(result)
