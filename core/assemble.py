import inspect
from solid2 import union, get_animation_time, import_scad
from core.renderable import Renderable

class Assemble(Renderable):

    def assemble(self, t=0):
        raise NotImplemented

    def render(self):
        t = get_animation_time()

        try:
            self.parts = self.assemble(t)
        except TypeError:
            self.parts = self.assemble()
        self.model = union()([
            self._assemble_part(part)
            for part in self.parts
        ])

        self.generate_scad()

    def _assemble_part(self, part):
        self.files.update(part.files)
        return part.assembled()

    def generate_stl(self, on_finish=None):
        for part in self.assemble(0):
            part.generate_stl(on_finish)
