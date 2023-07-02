from solid_framework.renderable import Renderable
from solid2 import rotate, translate


class Piece(Renderable):

    def render(self):
        self.model = self.shape()
        self.generate_scad()

    def shape(self):
        """This should return the actual solid"""
        raise NotImplemented
