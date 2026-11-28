# Arch Linux Post-Installer (`b450m-d3sh`)

Arch Linux equivalent of `ubuntu-post-installer` for setting up an existing Arch Linux Plasma 6 workstation, including packages built from [soltros/aur_pkgbuilds](https://github.com/soltros/aur_pkgbuilds).

## Usage

```bash
sudo bash run.sh --dry-run      # Preview the full installation plan
sudo bash run.sh                # Run full workstation setup
sudo bash run.sh --shell-only   # Configure Zsh, Starship, Nerd Fonts, and pacman aliases only
bash run.sh --user-settings     # Re-apply Plasma/GTK/user settings as your normal user
bash run.sh --antigravity-only  # Install Antigravity CLI as your normal user
```

### Options
- `--pkgbuilds-dir <path>`: Use a local `aur_pkgbuilds` checkout (defaults to `../aur_pkgbuilds` if present, otherwise clones `soltros/aur_pkgbuilds`)
- `--no-aur`: Skip third-party AUR packages in `config/aur.txt`
- `--no-flatpak`: Skip Flatpak packages in `config/flatpak.txt`
- `--user <name>`: Target desktop user when running with `sudo`

## Package Lists
- [config/pacman.txt](config/pacman.txt): Official Arch `pacman` packages (including `multilib` 32-bit Steam/Wine libraries and build dependencies for `aur_pkgbuilds`)
- [config/shell-pacman.txt](config/shell-pacman.txt): Shell-only `pacman` packages
- [config/soltros-aur.txt](config/soltros-aur.txt): Packages built and installed from `soltros/aur_pkgbuilds` via `makepkg -si`
- [config/aur.txt](config/aur.txt): Third-party AUR packages installed via `yay`/`paru`
- [config/flatpak.txt](config/flatpak.txt): Optional Flathub Flatpaks
