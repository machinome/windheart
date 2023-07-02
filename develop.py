#!/usr/bin/env python
import os
import sys
import argparse
import time
import asyncio
import importlib
import pyinotify
import inspect
from multiprocessing import Process
from subprocess import Popen

class Monitor(pyinotify.ProcessEvent):
    """Monitors .py files and generate STLs, and exit on any change"""
    def __init__(self, instance):
        super().__init__()

        wm = pyinotify.WatchManager()
        loop = asyncio.get_event_loop()
        pyinotify.AsyncioNotifier(wm, loop, default_proc_fun=self)

        instance.render()
        print("Rendered!")
        mask = pyinotify.IN_CLOSE_WRITE

        for path in instance.files:
            print(f'watching {path}')
            wm.add_watch(path, mask)

        instance.generate_stl(lambda: sys.exit(0))

    def process_default(self, event):
        if not event.maskname == 'IN_CLOSE_WRITE':
            return
        print(f'{event.pathname} changed, reloading')
        sys.exit(0)


def instantiate_class(class_path):
    try:
        module_name, class_name = class_path.rsplit(".", 1)
        module = importlib.import_module(module_name)
        custom_class = getattr(module, class_name)
        return custom_class()
    except (ImportError, AttributeError) as e:
        raise e


async def start_watch(class_path):
    instance = instantiate_class(class_path)
    Monitor(instance)
    while True:
        await asyncio.sleep(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Renders solid models into optimized scads and updates on changes')
    parser.add_argument('class_path', type=str, help='The qualifier for the class of the renderable')
    args = parser.parse_args()

    class_path = args.class_path

    def openscad():
        instance = instantiate_class(class_path)
        Popen(['openscad', instance.scad_file])

    def monitor():
        time.sleep(0.5)  # avoid racing openscad()
        loop = asyncio.get_event_loop()
        try:
            loop.run_until_complete(start_watch(class_path))
        except KeyboardInterrupt:
            sys.exit(-2)


    scad_proc = Process(target=openscad)
    scad_proc.start()

    exit_code = 0
    while exit_code >= 0:
        p = Process(target=monitor)
        p.start()
        try:
            p.join()
        except KeyboardInterrupt:
            exit_code = -1


    print(f"Exiting ({exit_code})...")
