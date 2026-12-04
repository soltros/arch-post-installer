# Arch Linux Post-Installer (`b450m-d3sh`)

Arch Linux workstation setup for the AMD `b450m-d3sh` profile. The desktop profile is Hyprland with xjeffw's Quickshell-based Hyprshell and Catppuccin Mocha. Kitty is the primary terminal. Thunar is the file manager, with GVfs backends for SMB and NFS plus removable-device support.

The installer does not remove existing desktop packages. It installs Hyprland and the shared services and tools needed after a Plasma removal. It retains PipeWire, NetworkManager, SDDM, Qt/GTK support, and the rest of the general workstation packages. Plasma packages, KDE application metapackages, Konsole settings, and Plasma widgets are not part of this profile.

## Run from a TTY

Preview the package plan, then run the installer from a TTY as your regular account:

```sh
sudo bash run.sh --dry-run
sudo bash run.sh --desktop hyprland
```

The script updates Arch with `pacman -Syu`, installs the selected profile, applies the Catppuccin GTK/cursor/SDDM themes, and configures the user account. SDDM is enabled for login; choose the Hyprland session there. You can also start `start-hyprland` directly from a TTY.

`--user-settings` applies user configuration without root. `--shell-only` installs Kitty, Zsh, Starship, fonts, and shell aliases. AUR packages and custom PKGBUILDs are skipped by default; pass `--aur` to opt in. `--no-flatpak` and `--allow-gaps` control other optional installs. `--antigravity-only` installs only the Antigravity CLI.

The first Hyprland login starts xjeffw/Hyprshell from `~/.local/share/hyprshell`; it provides the themed bar, dot-based workspace switcher, media controls, system tray, system status, notifications, and OSDs. CPU and memory indicators open `btop`, volume opens `pipemixer`, and the network and Bluetooth indicators open their corresponding Hyprland Settings sections. The installer removes the upstream Niri-only `AlphaModifier` property so this Hyprland setup works with Arch's `quickshell` package.

Thunar supports SMB browsing through GVfs; use a location such as `smb://server/share`. The profile also installs the GVfs NFS backend and `nfs-utils` for NFS client mounts. For NFS mounts, configure the mount in `/etc/fstab` or use `mount.nfs`.

## Package lists

- [config/pacman.txt](config/pacman.txt): shared workstation packages
- [config/desktops.json](config/desktops.json): Hyprland and file-manager packages
- [config/shell-pacman.txt](config/shell-pacman.txt): shell-only packages
- [config/soltros-aur.txt](config/soltros-aur.txt): optional packages from `soltros/aur_pkgbuilds` (install with `--aur`)
- [config/aur.txt](config/aur.txt): optional third-party AUR packages (install with `--aur`)
- [config/flatpak.txt](config/flatpak.txt): optional Flathub apps
