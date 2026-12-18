"""
* davidianstyle Templates
"""
# Local Imports
from src import CFG
from src.enums.layers import LAYERS
import src.helpers as psd
from src.templates import ExtendedTemplate, FullartTemplate, ExpeditionTemplate

"""
* Mods
"""


class DavidianstyleCollectorMod:
    """
    davidianstyle PSDs carry an "MTG" placeholder in the Set layer (pre-1.13 convention).
    Replace it with the set code, unless "Force Default Expansion Symbol" is on, in which
    case the "MTG" placeholder is kept (the old fork's Auto.Set.Symbol = False behavior).
    """

    def collector_info_basic(self) -> None:
        artist_layer = psd.getLayer(LAYERS.ARTIST, self.legal_group)
        set_layer = psd.getLayer(LAYERS.SET, self.legal_group)
        if self.layout.lang != "en":
            psd.replace_text(set_layer, "EN", self.layout.lang.upper())
        psd.replace_text(artist_layer, "Artist", self.layout.artist)
        if not CFG.symbol_force_default:
            psd.replace_text(set_layer, "MTG", self.layout.set)


"""
* Template Classes
* Reminder text is no longer force-stripped for these upstream, so the
* "respect config" edits from the old fork need no port.
"""


class DavidianstyleExtendedTemplate(DavidianstyleCollectorMod, ExtendedTemplate):
    """ExtendedTemplate using normal-extended-davidianstyle.psd."""


class DavidianstyleFullartTemplate(DavidianstyleCollectorMod, FullartTemplate):
    """FullartTemplate using normal-fullart-davidianstyle.psd."""


class DavidianstyleExpeditionTemplate(DavidianstyleCollectorMod, ExpeditionTemplate):
    """ExpeditionTemplate using znrexp-davidianstyle.psd."""
