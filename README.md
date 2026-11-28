# Arch Linux Post-Installer (`b450m-d3sh`)

Arch Linux equivalent of `ubuntu-post-installer` for setting up an existing Arch Linux workstation across multiple Wayland-centric desktops, including packages built from [soltros/aur_pkgbuilds](https://github.com/soltros/aur_pkgbuilds).

## Supported Wayland Desktops (`--desktop`)

| Profile | Desktop / Compositor | Display Manager |
|---|---|---|
| `plasma` (default) | KDE Plasma 6 (Wayland) | `sddm` |
| `gnome` | GNOME (Wayland) | `gdm` |
| `hyprland` | Hyprland + Waybar + Wofi + Mako | `sddm` |
| `sway` | Sway + Waybar + Wofi + Mako | `sddm` |
| `cosmic` | COSMIC Desktop | `cosmic-greeter` |

## Usage

```bash
sudo bash run.sh --desktop plasma --dry-run    # Preview KDE Plasma 6 plan (default)
sudo bash run.sh --desktop gnome --dry-run     # Preview GNOME Wayland plan
sudo bash run.sh --desktop hyprland --dry-run  # Preview Hyprland plan
sudo bash run.sh --desktop sway --dry-run      # Preview Sway plan
sudo bash run.sh --desktop cosmic --dry-run    # Preview COSMIC plan

sudo bash run.sh --desktop <profile>           # Run full workstation setup
sudo bash run.sh --shell-only                  # Configure Zsh, Starship, Nerd Fonts, and pacman aliases only
bash run.sh --user-settings --desktop <profile> # Re-apply desktop/user settings as your normal user
bash run.sh --antigravity-only                 # Install Antigravity CLI as your normal user
```

### Options
- `--desktop <plasma|gnome|hyprland|sway|cosmic>`: Wayland desktop profile (default: `plasma`)
- `--pkgbuilds-dir <path>`: Use a local `aur_pkgbuilds` checkout (defaults to `../aur_pkgbuilds` if present, otherwise clones `soltros/aur_pkgbuilds`)
- `--no-aur`: Skip third-party AUR packages in `config/aur.txt`
- `--no-flatpak`: Skip Flatpak packages in `config/flatpak.txt`
- `--user <name>`: Target desktop user when running with `sudo`

## Package Lists
- [config/pacman.txt](config/pacman.txt): Shared base Arch `pacman` packages (including `multilib` 32-bit Steam/Wine libraries and build dependencies for `aur_pkgbuilds`)
- [config/desktops.json](config/desktops.json): Per-desktop Wayland packages, display managers, and theme lists
- [config/shell-pacman.txt](config/shell-pacman.txt): Shell-only `pacman` packages
- [config/soltros-aur.txt](config/soltros-aur.txt): Packages built and installed from `soltros/aur_pkgbuilds` via `makepkg -si`
- [config/aur.txt](config/aur.txt): Third-party AUR packages installed via `yay`/`paru`
- [config/flatpak.txt](config/flatpak.txt): Optional Flathub Flatpaks
