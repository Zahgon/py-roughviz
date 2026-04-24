import os

from jinja2 import Template
from IPython.core.display import display, HTML

CURRENT_PATH = os.path.abspath(os.path.dirname(__file__))


class RenderEngine:
    def __init__(self, tmpl_file: str = "templates/jupyter_notebook.html"):
        tmpl_file = os.path.join(CURRENT_PATH, tmpl_file)
        self.tmpl_file = tmpl_file

    def render_notebook(self):
        pass

    show = render_notebook
