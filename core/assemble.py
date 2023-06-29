import inspect
from core.renderable import Renderable

class Assemble(Renderable):

    def assemble(self):
        raise NotImplemented

    def render(self):

        self.assemble()

        self.update_mtime()

        assembled_parts = []
        for part in self.parts:
            part.render()
            assembled = part.assembled()
            assembled_parts.append(assembled)

        self.model = sum(assembled_parts)

        self.generate_scad()

    def attach(self, part, *operations):
        part.render()
        for operation in operations:
            part.transform(operation)
        self.parts.append(part)
        self.files.update(part.files)
