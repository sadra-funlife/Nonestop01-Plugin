# Nonestop01-Plugin

# Prism Punch FX — BombSquad API 9

A global, visual-only plugin for BombSquad. Each accepted player punch triggers a cyan flash and a short spark burst.

## Features

- Targets **BombSquad API 9** (`# ba_meta require api 9`).
- Hooks the shared `bascenev1lib.actor.spaz.Spaz.on_punch_press` method.
- Works with standard game modes that use the built-in `Spaz` / `PlayerSpaz` character classes.
- Preserves the game's existing punch cooldown and state checks.
- Uses `bascenev1.emitfx` plus a short-lived cyan light node.
- Does not change damage, hit detection, movement, collision, or game physics.
- Restores the original punch method on app shutdown.

## Install with the Dev Console

After `prism_punch_fx.py` has been uploaded to this repository's `main` branch, copy the complete contents of [`DEV_CONSOLE_INSTALL.txt`](DEV_CONSOLE_INSTALL.txt) into BombSquad's Dev Console. The installer uses this repository's raw GitHub URL, so it will not download successfully until that upload exists. Restart the game, then enable **Prism Punch FX** in Plugin Manager if it is not already enabled.

## Manual install

Place [`prism_punch_fx.py`](prism_punch_fx.py) in BombSquad's user Python scripts folder (`python_directory_user`), restart the game, and enable the plugin in Plugin Manager.

## Compatibility

The effect is called for player-controlled Spazzes after the stock punch method accepts the input. Third-party modes or custom characters that replace `on_punch_press` instead of inheriting/calling the built-in method may not trigger the effect. Other plugins patching the same method can also affect compatibility.

## Test status

The source passed Python syntax compilation and a local stub test of the hook, effect calls, and shutdown restoration. It has **not** yet been tested inside a live BombSquad API 9 game; please treat in-game verification as still pending.

## API references

- [API 9 `Spaz` reference](https://docs.ballistica.net/api9/bascenev1lib/actor/spaz.html)
- [API 9 `PlayerSpaz` reference](https://docs.ballistica.net/api9/bascenev1lib/actor/playerspaz.html)
- [API 9 `bascenev1.emitfx`](https://docs.ballistica.net/api9/bascenev1.html)
- [API 9 `babase.Plugin`](https://docs.ballistica.net/api9/babase.html)
