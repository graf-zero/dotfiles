# Dotfiles

Selected settings for Hyprland, Niri, Ghostty, Kitty, Noctalia,
Plasma/Dolphin colors, and the SDDM theme. Arch Linux, Wayland, Aetheria.

## Contents

| Directory | Scope |
| --- | --- |
| config/bash | Bash prompt using terminal palette colors |
| config/hypr | Hyprland Lua, key bindings, Noctalia startup, Aetheria borders |
| config/niri | Niri, Polish keyboard layout, Ghostty, Fuzzel; no panel or screen locker |
| config/ghostty | Aetheria and Iosevka Nerd Font Mono |
| config/kitty | The same ANSI palette and Iosevka font |
| config/noctalia | Palette and overlay; application theme generation disabled |
| plasma/color-schemes | KDE colors only; no session data or panel layout |
| system/sddm.conf.d | Selection of an already installed SilentSDDM theme |

## Installing selected settings

Review and install the files manually. Back up existing settings outside
this repository before replacing them. Files under `config/NAME/` belong
in `~/.config/NAME/`. Check dependencies and existing settings before copying.

For the Bash prompt, copy `config/bash/prompt.bash` to `~/.config/bash/prompt.bash`
and source it from your existing `~/.bashrc` after any other `PS1` setting:

```bash
source ~/.config/bash/prompt.bash
```

This changes the prompt in all Bash terminals; its colors follow the terminal palette.

For Kitty, if you do not have a configuration yet, run from this repository:

```bash
mkdir -p ~/.config/kitty
cp -n config/kitty/kitty.conf ~/.config/kitty/kitty.conf
kitty
```

Ghostty needs the configuration, CSS, and theme files under `config/ghostty`;
the theme include is relative to `config.ghostty`. The active-tab highlight
uses an Aetheria-specific color. Hyprland needs its main file and `themes/aetheria.lua`.
The module path is resolved from the location of the configuration file.
Dependencies: Hyprland, Noctalia, Ghostty, Dolphin, wpctl, brightnessctl,
and playerctl. Niri also uses Fuzzel and xwayland-satellite.
Font package: ttf-iosevka-nerd. Compositor configuration depends on the version.

For Plasma colors, copy the `.colors` file to `~/.local/share/color-schemes/`,
then run these commands separately in your Plasma session:

```bash
plasma-apply-colorscheme Aetheria
plasma-apply-colorscheme --accent-color '#BE3F50'
```

These commands apply the color scheme and accent. Configure panels, icons,
and wallpaper separately. Dolphin uses `QT_QPA_PLATFORMTHEME=kde` in Hyprland.

SDDM: the file under `system/` is a system configuration example.
Install and test SilentSDDM and its Qt6 dependencies first.
The selected theme preset is `configs/default.conf`. Copying the override
does not install the theme. Do not restart SDDM during an active session.

## Key bindings

- Hyprland: Super+Q opens Ghostty, Super+R opens the Noctalia launcher,
  Super+E opens Dolphin, Super+C closes a window, Super+M exits the session.
- Niri: Super+T opens Ghostty, Super+D opens Fuzzel, Super+Q closes a window,
  Super+arrow keys move focus, Super+Shift+E exits the session.

## Validation status

The Hyprland, Niri, Ghostty, and Kitty configurations passed local parser
validation. Check their appearance in a running session.
The Niri configuration is intended for an initial session test; its panel,
wallpaper, and screen locker still need to be configured.
This collection does not install packages or services.
These files are independent of the local theme switcher.

Before publishing changes, read the [privacy review](PRIVACY.md),
[sources and licenses](SOURCES.md), and [Git instructions](PUBLISHING.md).
