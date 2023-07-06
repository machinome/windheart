import os
import sys
import time
import inspect
import importlib
import pyinotify
from subprocess import Popen
from solid2 import (scad_render, import_scad, import_stl,
                    translate, rotate, union, color,
                    get_animation_time)

BUILD_DIR = "_build"


def warn(msg):
    print(msg)


class Node:

    # The rendering colors
    color = None
    optimized_color = None

    # Nodes can be marked as dev to avoid optimization
    dev = False

    # Nodes should preferably render as a solid2 object or a list of Nodes
    # If a node renders as a list containing a solid2 object, hybrid should
    # be marked as True to avoid a warning
    hybrid = False

    # A base axis for rotation, so parent node does not need to know it
    axis = None

    def __init__(self, *args, name=None):
        # Name uniquely identifies a set of parameters of an instance.
        if not name:
            name = ','.join([str(arg) for arg in args])

        # A list of rotations and translations to be applied to object
        # after rendering. Operations done this way will be applied after
        # optimization.
        self.operations = []

        # The source file for this Node is stored and used as
        # a base for scad and stl file paths
        self.src = inspect.getfile(self.__class__)

        self.build_dir = os.path.join(
            os.path.relpath(BUILD_DIR),
            os.path.relpath(os.path.dirname(self.src)),
        )

        script = self.src.split('/')[-1][:-3]
        basename = f'{script}-{name}' if name else script
        basepath = os.path.join(self.build_dir, basename)

        self.scad_file = f'{basepath}.scad'
        self.stl_file = f'{basepath}.stl'
        self.lock_file = f'{basepath}.stl.lock'
        self.local_stl = f'{basename}.stl'

        # Track source of this node and all children
        self.files = set([self.src])

        # Indicates if self.time has been acessed
        self.depends_on_time = False

        # This determines if stl can be generated for this Node
        self.optimizable = not self.hybrid and not self.dev

        # Holds the result of render()
        self.model = None

        self._make_build_dirs()

    @property
    def time(self):
        """The $t variable, the animation time from 0 to 1
        If acessed, Node won't be optimized as STL
        """
        self.depends_on_time = True
        return get_animation_time()

    #####################################################
    # Transformations that can be applied to Node after
    # optimization
    def rotate(self, angle, axis = None):
        if axis is None:
            axis = self.axis
        return self.transform(rotate(angle, axis))

    def translate(self, *argz):
        return self.transform(translate(*argz))

    def transform(self, operation):
        self.operations.append(operation)
        return self

    def assemble(self):
        """Renders this node and returns an optimized version
        with all operations applied"""
        children = self._render_as_list()

        # Store type to check if this is a hybrid node
        sample_type = None
        current_type = None

        rendered = []
        for child in children:

            if type(child) is type(self):
                raise Exception(f"{self.__class__}.render() cannot return its own type")

            if type(child).__module__.startswith('solid2.core.builtins'):
                rendered.append(child)
                current_type = 'primary'

            elif issubclass(type(child), Node):
                rendered.append(child.assemble())
                self.files.update(child.files)
                current_type = 'node'
                self.optimizable = False

            else:
                raise Exception(f"{self.__class__}.render() returned invalid type {type(child)}")

            sample_type = sample_type or current_type

            if not self.hybrid and not current_type == sample_type:
                self.optimizable = False

                warn(f"Warning: {self.__class__} generates primaries that cannot be optimized. "
                     "Mark it as hybrid to remove this warning")

        self.model = union()(rendered)
        self.generate_scad()

        optimized = self.import_optimized()

        for operation in self.operations:
            try:
                optimized = operation(optimized)
            except:
                import ipdb; ipdb.set_trace()
                pass

        return optimized

    def _render_as_list(self):
        """Renders all nodes as a list"""
        children = self.render()
        if not type(children) in (list, tuple):
            return [children]
        return children

    def import_optimized(self):
        if self.optimizable and self._up_to_date(self.stl_file):
            return import_stl(self.local_stl)
        return self.model

    @property
    def mtime(self):
        """Maximum mtime in source file of all nodes rendered inside this one"""
        return max([
            os.path.getmtime(path)
            for path in self.files
        ])

    def render(self):
        raise NotImplementedError

    @property
    def scad_code(self):
        return scad_render(self.model)

    def generate_scad(self):
        open(self.scad_file, 'w').write(self.scad_code)

    def trigger_stl(self):
        self.assemble()
        children = self._render_as_list()
        for child in children:
            if issubclass(type(child), Node):
                child.trigger_stl()
        self.generate_stl()

    @property
    def _stl_generation_locked(self):
        try:
            fh = open(self.lock_file)
        except FileNotFoundError:
            return False

        try:
            pid = int(fh.read())
        except ValueError:
            return False

        try:
            os.kill(pid, 0)
            return True
        except ProcessLookupError:
            return False

    def generate_stl(self):
        if self._up_to_date(self.stl_file) or \
           self.dev or \
           not self.optimizable or \
           self._stl_generation_locked:
            return

        fh = open(self.lock_file, 'w')

        try:
            os.remove(self.stl_file)
        except FileNotFoundError:
            pass

        proc = Popen(['openscad', self.scad_file, '-o', self.stl_file])

        fh.write(f'{proc.pid}')
        fh.close()

        raise StlRenderStart(proc, self.stl_file, self.mtime, self.lock_file)

    def _up_to_date(self, path):
        return (
            os.path.exists(path) and
            os.path.getmtime(path) == self.mtime
        )

    def _make_build_dirs(self):
        path = self.build_dir.split('/')
        build_dirs = []
        while path:
            build_dirs.append(path.pop(0))
            build_dir = '/'.join(build_dirs)
            if not os.path.exists(build_dir):
                try:
                    os.mkdir(build_dir)
                except:
                    import ipdb; ipdb.set_trace()
                    pass


class StlRenderStart(BaseException):

    def __init__(self, proc, stl_file, mtime, lock_file):
        super().__init__()
        self.proc = proc
        self.stl_file = stl_file
        self.mtime = mtime
        self.lock_file = lock_file

    def finish(self):
        os.utime(self.stl_file, (time.time(), self.mtime))
        if os.path.exists(self.lock_file):
            os.remove(self.lock_file)
