from pathlib import Path
import importlib
import os

# Get all Python files in the current directory
current_dir = Path(__file__).parent
py_files = [f[:-3] for f in os.listdir(current_dir) if f.endswith('.py') and f != '__init__.py']

# Import all modules
for module_name in py_files:
    module = importlib.import_module(f'.{module_name}', package=__package__)
    # Get all classes from the module
    classes = {name: obj for name, obj in module.__dict__.items() 
              if isinstance(obj, type) and obj.__module__ == module.__name__}
    # Add classes to the current namespace
    globals().update(classes)

# Clean up namespace
del Path, importlib, os, current_dir, py_files, module_name