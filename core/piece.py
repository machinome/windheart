import os
import time
import inspect
from subprocess import Popen
from solid import scad_render



class Piece:

    name = None
    # Turn to true to work with scad instead of stl
    dev = False

    def __init__(self, build_path='_build'):
        if self.name is None:
            self.name = self.__class__.__name__.lower()

        build_path = os.path.realpath(build_path)

        self.build_path = build_path

        self.src = inspect.getfile(self.__class__)

        self._make_build_dirs()

        self.stl_file = self._path('stl')
        self.scad_file = self._path('scad')

        self.mtime = os.path.getmtime(self.src)

        self.model = self.make()

        self._compile()

    def make(self):
        """This should return the actual solid"""
        raise NotImplemented

    def generate_scad(self):
        scad_code = scad_render(self.model)
        open(self.scad_file, 'w').write(scad_code)
        self._sync_mtime(self.scad_file)

    def generate_stl(self):
        proc = Popen(['openscad', self.scad_file, '-o', self.stl_file])
        proc.communicate()
        proc.wait()
        time.sleep(1)
        proc.terminate()
        self._sync_mtime(self.stl_file)

    def _compile(self):
        if not self._up_to_date(self.scad_file):
            self.generate_scad()
        if not self._up_to_date(self.stl_file):
            self.generate_stl()

    def _up_to_date(self, path):
        return (
            os.path.exists(path) and
            os.path.getmtime(path) == self.mtime
        )

    def _sync_mtime(self, path):
        os.utime(path, (time.time(), self.mtime))

    def _make_build_dirs(self):
        paths = [
            self.build_path,
            os.path.join(self.build_path, 'stl'),
            os.path.join(self.build_path, 'scad'),
        ]
        for path in paths:
            if not os.path.exists(path):
                os.mkdir(path)

    def _path(self, file_type):
        return os.path.join(
            self.build_path,
            file_type,
            f'{self.name}.{file_type}',
        )
