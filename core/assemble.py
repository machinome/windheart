import inspect
from solid2 import union, get_animation_time
from core.renderable import Renderable

class Assemble(Renderable):

    def assemble(self):
        raise NotImplemented

    def animate(self, t):
        pass

    def render(self):
        self.model = self.assembled()
        self.update_mtime()
        self.generate_scad()

    def assembled(self):
        self.parts = []
        self.assemble()
        for part in self.parts:
            part.commit_position()
        self.animate(get_animation_time())
        assembled_parts = []
        for part in self.parts:
            part.render()
            assembled = part.assembled()
            assembled_parts.append(assembled)

        return union()(assembled_parts)

    def attach(self, part, *operations):
        part.render()
        for operation in operations:
            part.transform(operation)
        self.parts.append(part)
        self.files.update(part.files)
