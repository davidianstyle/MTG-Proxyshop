"""
* davidianstyle Templates
"""
# Standard Library Imports
from functools import cached_property

# Local Imports
from src import CFG
from src.enums.layers import LAYERS
import src.helpers as psd
from src.templates import ExtendedTemplate, FullartTemplate, ExpeditionTemplate, NormalTemplate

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


class StainedGlassTemplate(DavidianstyleCollectorMod, NormalTemplate):
    """
    Stained Glass template introduced in Dominaria United.

    Ported from the pre-1.13 fork (proxyshop/plugins/davidianstyle). The old fork added
    3/4/5-color ordering to frame_logic.py behind a Color.Identity.Max setting; upstream
    now orders multicolor identities itself (frame_logic.get_ordered_colors), so this
    template opts in to 3-5 color pinlines (and 3-color backgrounds) directly.
    """
    template_suffix = "Stained Glass"

    @cached_property
    def pinlines(self) -> str:
        """str: Use the full 3-5 color identity instead of Gold."""
        if self.layout.pinlines == LAYERS.GOLD and 3 <= len(self.identity or "") <= 5:
            return self.identity
        return self.layout.pinlines

    @cached_property
    def background(self) -> str:
        """str: Use the 3-color identity background instead of Gold."""
        background = super().background
        if background == LAYERS.GOLD and len(self.identity or "") == 3:
            return self.identity
        return background

    def enable_frame_layers(self) -> None:
        """No twins or background; PT box, pinlines and crown share the pinlines color."""

        # PT box only (twins stay hidden)
        if self.is_creature and self.pt_layer:
            self.pt_layer.visible = True

        # Pinlines (land or non-land group)
        if self.pinlines_layer:
            self.pinlines_layer.parent.visible = True
            self.pinlines_layer.visible = True

        # Legendary crown
        if self.is_legendary and self.crown_layer:
            self.crown_layer.visible = True

    def collector_info_basic(self) -> None:
        """Show the Set and Pen layers, then fill set/artist like the other davidianstyle PSDs."""
        set_layer = psd.getLayer(LAYERS.SET, self.legal_group)
        pen_layer = psd.getLayer("Pen", self.legal_group)
        artist_layer = psd.getLayer(LAYERS.ARTIST, self.legal_group)
        if set_layer and not CFG.symbol_force_default:
            set_layer.visible = True
        if pen_layer:
            pen_layer.visible = True
        if artist_layer:
            artist_layer.visible = True
        super().collector_info_basic()
