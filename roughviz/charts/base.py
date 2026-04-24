import os
import json
import uuid
from numbers import Number
from typing import Optional, Union

import pandas as pd

from roughviz.render.engine import RenderEngine


DATA_TYPE = (".csv", ".tsv")
DATA_KEYS = {"labels", "values"}
DEFAULT_MARGIN = {"top": 50, "right": 20, "bottom": 70, "left": 100}


class BaseChart(RenderEngine):
    """
    This is the base class where all charts are inherited from
    """

    BASE_KWARGS = {
        "title": "title",
        "interactive": "interactive",
        "bowing": "bowing",
        "fill_style": "fillStyle",
        "fill_weight": "fillWeight",
        "stroke_width": "strokeWidth",
        "roughness": "roughness",
        "tooltip_fontsize": "tooltipFontSize",
        "title_fontsize": "titleFontSize",
        "width": "width",
        "height": "height",
        "margin": "margin",
    }

    def __init__(
        self,
        data,
        values: Optional[str] = None,
        labels: Optional[str] = None,
        title: Optional[str] = None,
        title_fontsize: Optional[Union[int, float]] = 0.95,
        width: Optional[int] = 800,
        height: Optional[int] = 600,
        interactive: bool = True,
        bowing: Optional[float] = 0.2,
        fill_style: Optional[str] = "cross-hatch",
        fill_weight: Optional[Union[int, float]] = 0,
        stroke_width: Optional[Union[int, float]] = 1,
        roughness: Optional[Union[int, float]] = 1,
        margin: Optional[dict] = None,
        tooltip_fontsize: Optional[Union[int, float]] = 0.95,
        **kwargs,
    ):
        super().__init__()
        self.opts: dict = {}

        self.data = data
        self._check_input_data(data)

        # Allow pd.DataFrame as inputs
        if isinstance(data, pd.DataFrame):
            if not (labels in data and values in data):
                raise ValueError("values and labels must be dataframe column names")
            data = {
                "values": data[values].values.tolist(),
                "labels": data[labels].values.tolist(),
            }

        self._assign_input_values(labels, values)
        self.opts["data"] = data

        self.opts["title"] = self._xstr(title)
        self.opts["margin"] = margin or DEFAULT_MARGIN

        self.opts["width"] = width
        self.opts["height"] = height
        self.opts["interactive"] = interactive
        self.opts["bowing"] = bowing
        self.opts["fillStyle"] = fill_style
        self.opts["fillWeight"] = fill_weight
        self.opts["strokeWidth"] = stroke_width
        self.opts["roughness"] = roughness
        self.opts["tooltipFontSize"] = tooltip_fontsize
        self.opts["titleFontSize"] = title_fontsize

    def render_to_tmpl(self):
        """This method is used to render the content to the template
        """
        pass

    @staticmethod
    def _check_input_data(data):
        """Check the input data type and format.
        """
        pass

    def _assign_input_values(self, labels, values):
        """Assign the values for input data.
        """
        pass

    def _addition_conversion(self):
        pass

    def _convert_fontsize_unit(self):
        pass

    @staticmethod
    def _xstr(s):
        pass

    @staticmethod
    def _fontsize_converter(size):
        """Convert the fontsize if it is numeric. Since the unit of fontsize in roughviz is `rem`."""
        pass

    def set_title(self, title: str, fontsize: Optional[Union[int, float]] = None):
        """Set the title for plots.

        Args:
            title: the title of the plot
            fontsize: the fontsize of the title, if None, use the default size.
        """
        pass

    def set_xlabel(self, xlabel: str, fontsize: Optional[Union[int, float]] = None):
        """Set the xlabel for plots.

        Args:
            xlabel: the xlabel of the plot
            fontsize: the fontsize of the xlabel, if None, use the default size.
        """
        pass

    def set_ylabel(self, ylabel: str, fontsize: Optional[Union[int, float]] = None):
        """Set the ylabel for plots.

        Args:
            ylabel: the ylabel of the plot
            fontsize: the fontsize of the ylabel, if None, use the default size.
        """
        pass

    def set_figsize(self, figsize: tuple):
        """Set the figsize for plots, in a format of (width, height).

        Args:
            figsize: the figsize of the plot
        """
        pass

    def set_legend(self, legend: bool = True, legend_position: Optional[str] = "right"):
        """Set the legend for plots.

        Args:
            legend: if having legend or not, default is True.
            legend_position: the fontsize of the title, default is right.
        """
        pass

    def _set_kwargs(self, mapping: Optional[dict] = None, **kwargs):
        """Making a mapping for keyword arguments due to syntax difference and assign corresponding
        values to mapped keywords.
        """
        pass
