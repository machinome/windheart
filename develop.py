#!/usr/bin/env python
import os
import sys
import argparse
import asyncio
import importlib
import pyinotify
import inspect


class EventHandler(pyinotify.ProcessEvent):
    def __init__(self, class_path, instance):
        super().__init__()
        self.class_path = class_path
        self.instance = instance
        self.nmodules = 0
        self.module_index = {}
        self._index_modules()

    def _index_modules(self):
        if len(sys.modules) == self.nmodules:
            return
        for name in sys.modules:
            module = sys.modules[name]
            try:
                path = inspect.getfile(module)
                self.module_index[path] = module
            except TypeError:
                continue
        self.nmodules = len(sys.modules)

    def process_default(self, event):
        if event.pathname.endswith('.py') and event.maskname == 'IN_CLOSE_WRITE':
            self._index_modules()
            try:
                module = self.module_index[event.pathname]
                importlib.reload(module)
                print(f'{event.pathname} reloaded')
            except KeyError:
                return

            try:
                self.instance = instantiate_class(self.class_path)
                print(f"{self.instance.__class__.__name__} reloaded")
            except (ImportError, AttributeError) as e:
                print(f"Erro ao reinstantiar a classe: {e}")


def instantiate_class(class_path):
    try:
        module_name, class_name = class_path.rsplit(".", 1)
        module = importlib.import_module(module_name)
        importlib.reload(module)
        custom_class = getattr(module, class_name)
        instance = custom_class()
        return instance
    except (ImportError, AttributeError) as e:
        raise ImportError(f"Erro ao importar a classe: {e}")


async def watch_directory(directory, class_path, instance):
    wm = pyinotify.WatchManager()
    loop = asyncio.get_event_loop()

    handler = EventHandler(class_path, instance)
    notifier = pyinotify.AsyncioNotifier(wm, loop, default_proc_fun=handler)

    mask = pyinotify.IN_CLOSE_WRITE
    wdd = wm.add_watch(directory, mask, rec=True)

    for base in instance.__class__.__bases__:
        path = inspect.getfile(base)
        directory = os.path.dirname(path)
        wm.add_watch(directory, mask, rec=True)

    while True:
        await asyncio.sleep(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Monitora o código fonte de uma classe Python e reinstantia o objeto se houver alterações.')
    parser.add_argument('class_path', type=str, help='Caminho da classe Python (formato: modulo.arquivo.Classe)')
    args = parser.parse_args()

    class_path = args.class_path

    try:
        instance = instantiate_class(class_path)
        directory_to_watch = os.path.dirname(instance.src)

        from subprocess import Popen
        Popen(['openscad', instance.scad_file])
        loop = asyncio.get_event_loop()
        try:
            loop.run_until_complete(watch_directory(directory_to_watch, class_path, instance))
        except KeyboardInterrupt:
            pass
        finally:
            loop.close()

    except ImportError as e:
        print(f"Erro ao instanciar a classe: {e}")
