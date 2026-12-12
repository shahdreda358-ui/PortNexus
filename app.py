
import os
import runpy

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

main_file = os.path.join(ROOT_DIR, "page.py")

runpy.run_path(main_file, run_name="__main__")
