# ba_meta require api 9
"""Prism Punch FX: a global, visual-only punch effect for BombSquad API 9."""

from __future__ import annotations

import logging

import babase
import bascenev1 as bs


plugman = {
    "plugin_name": "prism_punch_fx",
    "description": "Adds a cyan flash and spark burst whenever a player throws a punch.",
    "external_url": "https://github.com/sadra-funlife/Nonestop01-Plugin",
    "authors": [{"name": "sadra-funlife", "email": "", "discord": ""}],
    "version": "1.0.0",
}


# ba_meta export babase.Plugin
class Main(babase.Plugin):
    """Install the effect on the shared Spaz punch input path."""

    def __init__(self) -> None:
        self._spaz_class = None
        self._original_punch_press = None
        self._patched_punch_press = None

    def on_app_running(self) -> None:
        """Hook the common Spaz punch method once the app is running."""
        if babase.app.env.api_version != 9:
            babase.screenmessage(
                "Prism Punch FX requires BombSquad API 9.",
                color=(1.0, 0.25, 0.25),
            )
            return

        from bascenev1lib.actor.spaz import Spaz

        # Avoid wrapping the same method more than once in a single run.
        if getattr(Spaz, "_prism_punch_fx_installed", False):
            return

        original = Spaz.on_punch_press
        plugin = self

        def _punch_press_with_prism_fx(spaz: Spaz) -> None:
            # The stock method enforces the game's punch cooldown and state
            # checks. We only add a cosmetic effect after an accepted press.
            previous_punch_time = spaz.last_punch_time_ms
            original(spaz)

            if (
                spaz.last_punch_time_ms != previous_punch_time
                and spaz.source_player is not None
                and spaz.node
            ):
                plugin._emit_prism_effect(spaz)

        Spaz.on_punch_press = _punch_press_with_prism_fx
        Spaz._prism_punch_fx_installed = True
        self._spaz_class = Spaz
        self._original_punch_press = original
        self._patched_punch_press = _punch_press_with_prism_fx

        babase.screenmessage(
            "Prism Punch FX enabled",
            color=(0.35, 0.9, 1.0),
        )

    @staticmethod
    def _emit_prism_effect(spaz: object) -> None:
        """Emit harmless particles and a short-lived cyan point light."""
        try:
            node = bs.existing(spaz.node)  # type: ignore[attr-defined]
            if node is None:
                return

            pos = node.position
            vel = node.velocity
            effect_pos = (pos[0], pos[1] + 0.85, pos[2])
            inherited_velocity = (
                float(vel[0]) * 0.18,
                float(vel[1]) * 0.18,
                float(vel[2]) * 0.18,
            )

            # Two small spark layers give the effect a brighter center.
            bs.emitfx(
                position=effect_pos,
                velocity=inherited_velocity,
                count=16,
                scale=0.72,
                spread=0.32,
                chunk_type="spark",
            )
            bs.emitfx(
                position=effect_pos,
                velocity=inherited_velocity,
                count=7,
                scale=0.42,
                spread=0.5,
                chunk_type="spark",
                emit_type="stickers",
            )

            # The light is purely visual and is removed automatically.
            light = bs.newnode(
                "light",
                attrs={
                    "position": effect_pos,
                    "color": (0.2, 0.78, 1.0),
                    "radius": 0.3,
                    "intensity": 0.0,
                    "height_attenuated": False,
                    "lights_volumes": False,
                },
            )
            bs.animate(
                light,
                "intensity",
                {0.0: 0.0, 0.035: 0.85, 0.16: 0.0},
            )
            bs.animate(light, "radius", {0.0: 0.25, 0.16: 1.15})
            bs.timer(0.19, light.delete)

        except Exception:
            # A visual issue must never interfere with the normal punch.
            logging.exception("Prism Punch FX could not create its effect.")

    def on_app_shutdown(self) -> None:
        """Restore the original method when the app is shutting down."""
        spaz_class = self._spaz_class
        original = self._original_punch_press
        patched = self._patched_punch_press

        if (
            spaz_class is not None
            and original is not None
            and getattr(spaz_class, "on_punch_press", None) is patched
        ):
            spaz_class.on_punch_press = original
            try:
                delattr(spaz_class, "_prism_punch_fx_installed")
            except AttributeError:
                pass

        self._spaz_class = None
        self._original_punch_press = None
        self._patched_punch_press = None
