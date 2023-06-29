from core.renderable import Renderable
from solid2 import rotate, translate


class Piece(Renderable):

    # Turn to true to work with scad instead of stl
    dev = True

    def render(self):
        self.model = self.shape()

        self.generate_scad()

        if not self.dev:
            self.generate_stl()

    def shape(self):
        """This should return the actual solid"""
        raise NotImplemented
