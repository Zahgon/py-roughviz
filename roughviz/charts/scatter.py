import pandas as pd

from roughviz.charts.base import BaseChart

DEFAULT_COLORS = [
    "coral",
    "skyblue",
    "#66c2a5",
    "tan",
    "#8da0cb",
    "#e78ac3",
    "#a6d854",
    "#ffd92f",
    "tan",
    "orange",
]
DATA_TYPE = (".csv", ".tsv")
SCATTER_DATA_KEYS = {"x", "y"}


class Scatter(BaseChart):
    CHART_TYPE = "Scatter"
    SCATTER_KWARGS = {
        "xlabel": "xLabel",
        "ylabel": "yLabel",
        "axis_fontsize": "axisFontSize",
        "label_fontsize": "labelFontSize",
        "axis_roughness": "axisRoughness",
        "axis_stroke_width": "axisStrokeWidth",
        "inner_stroke_width": "innerStrokeWidth",
        "padding": "padding",
        "highlight": "highlight",
        "stroke": "stroke",
        "radius": "radius",
        "colors": "colors",
        "color_zero": "colorZero",
        "simplification": "simplification",
    }

    def __init__(
        self,
        data,
        x=None,
        y=None,
        xlabel=None,
        ylabel=None,
        axis_fontsize=1.5,
        label_fontsize=2,
        axis_roughness=0.5,
        axis_stroke_width=0.5,
        colors=None,
        color_zero=False,
        font="Gaegu",
        highlight="coral",
        inner_stroke_width=0,
        stroke="black",
        simplification=0.2,
        radius=8,
        **kwargs
    ):
        super().__init__(data, x, y)

        # Allow pd.DataFrame as inputs
        if isinstance(data, pd.DataFrame):
            if not (x in data and y in data):
                raise ValueError("x and y must be dataframe column names")
            data = {"x": data[x].values.tolist(), "y": data[y].values.tolist()}
            self.opts["data"] = data

        self._assign_input_values(x, y)

        self.opts["colors"] = colors or DEFAULT_COLORS

        self.opts["xLabel"] = self._xstr(xlabel)
        self.opts["yLabel"] = self._xstr(ylabel)

        self.opts["axisFontSize"] = axis_fontsize
        self.opts["labelFontSize"] = label_fontsize
        self.opts["colorZero"] = color_zero
        self.opts["font"] = font
        self.opts["radius"] = radius
        self.opts["axisRoughness"] = axis_roughness
        self.opts["axisStrokeWidth"] = axis_stroke_width
        self.opts["highlight"] = highlight
        self.opts["innerStrokeWidth"] = inner_stroke_width
        self.opts["simplification"] = simplification
        self.opts["stroke"] = stroke
        self._set_kwargs(**kwargs)

    @staticmethod
    def _check_input_data(data):
        pass

    def _assign_input_values(self, x, y):
        pass

    def set_options(self, **kwargs):

        pass
