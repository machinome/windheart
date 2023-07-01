import os
import sys
import time
import inspect
import importlib
import pyinotify
from subprocess import Popen
from solid2 import (scad_render, import_scad, import_stl,
                    translate, rotate)

BUILD_PATH = "_build"
BUILD_PATH = os.path.realpath(BUILD_PATH)


class Renderable:

    name = None
    dev = False

    axis = [1, 0, 0]

    def __init__(self, *args):
        if self.name is None:
            self.name = self.__class__.__name__.lower()
        self.operations = []

        self.src = inspect.getfile(self.__class__)
        self.model = None
        self.files = set([self.src])
        self.scad_file = self._path('scad', args)
        self.stl_file = self._path('stl', args)

        self._make_build_dirs()

    def rotate(self, angle, axis=None):
        if axis is None:
            axis = self.axis
        self.transform(rotate(angle, axis))

    def translate(self, *argz):
        self.transform(translate(*argz))

    def transform(self, operation):
        self.operations.append(operation)

    def assembled(self):
        self.render()
        rendered = self.rendered
        for operation in self.operations:
            rendered = operation(rendered)
        return rendered

    @property
    def mtime(self):
        return max([
            os.path.getmtime(path)
            for path in self.files
        ])

    @property
    def rendered(self):
        if self._up_to_date(self.stl_file):
            return import_stl(self.stl_file)
        return self.model

    def render(self):
        raise NotImplemented

    def scad_code(self):
        return scad_render(self.model)

    def generate_scad(self):
        scad_code = self.scad_code()
        open(self.scad_file, 'w').write(scad_code)

    def generate_stl(self, on_finish=None):
        if self._up_to_date(self.stl_file) or self.dev:
            return
        sys.stdout.write(f"Building {self.stl_file}... ")
        sys.stdout.flush()
        proc = Popen(['openscad', self.scad_file, '-o', self.stl_file])
        proc.communicate()
        proc.wait()
        time.sleep(1)
        proc.terminate()
        self._sync_mtime(self.stl_file)
        print("done, reloading")
        if on_finish:
            on_finish()

    def _up_to_date(self, path):
        return (
            os.path.exists(path) and
            os.path.getmtime(path) == self.mtime
        )

    def _sync_mtime(self, path):
        os.utime(path, (time.time(), self.mtime))

    def _make_build_dirs(self):
        paths = [
            BUILD_PATH,
            os.path.join(BUILD_PATH, 'stl'),
            os.path.join(BUILD_PATH, 'scad'),
        ]
        for path in paths:
            if not os.path.exists(path):
                os.mkdir(path)

    def _path(self, file_type, args):
        name_parts = [self.name] + [str(arg) for arg in args]
        name = ','.join(name_parts)
        return os.path.join(
            BUILD_PATH,
            file_type,
            f'{name}.{file_type}',
        )
