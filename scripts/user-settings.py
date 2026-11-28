#!/usr/bin/env python3
"""Install desktop settings as the logged-in user, preserving existing shell config."""
import argparse
import datetime
import os
from pathlib import Path
import shutil
import subprocess
import sys
from shell_settings import configure_shell
from flatpak_desktop import configure_flatpak_desktop


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root', nargs='?', default=str(Path(__file__).resolve().parents[1]))
    p.add_argument('--desktop', default='plasma', choices=['plasma', 'gnome', 'hyprland', 'sway', 'cosmic'])
    return p.parse_args(argv)


def install(root, home, desktop='plasma'):
    if os.geteuid() == 0:
        raise RuntimeError('User settings must run without root privileges')
    configure_shell(root, home)
    configure_flatpak_desktop(home)
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    backup = home / '.local/state/arch-post-installer/backups' / stamp

    def write(path, text):
        if path.exists() and path.read_text() == text:
            return
        if path.exists():
            dest = backup / path.relative_to(home)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)
        path.parent.mkdir(parents=True, exist_ok=True)
        temp = path.with_name(path.name + '.soltros-tmp')
        temp.write_text(text)
        temp.replace(path)

    for name in ['kdeglobals', 'kwinrc', 'plasmarc', 'kcminputrc', 'kglobalshortcutsrc',
                 'gtk-3.0/settings.ini', 'gtk-4.0/settings.ini']:
        p = home / '.config' / name
        if p.is_file():
            b = backup / '.config' / name
            b.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, b)

    assets = root / 'assets/user'
    for source in assets.rglob('*'):
        if source.is_file():
            text = source.read_text().replace('${HOME}', str(home))
            write(home / source.relative_to(assets), text)

    base = home / '.local/share/ubuntu-setup'
    subprocess.run(['python3', str(base / 'fresh/configure.py'), str(home), str(base / 'fresh/catppuccin-mocha.json')], check=True)

    service_wants = home / '.config/systemd/user/default.target.wants'
    service_wants.mkdir(parents=True, exist_ok=True)
    ydotool = service_wants / 'ydotool.service'
    if not ydotool.exists() and not ydotool.is_symlink():
        ydotool.symlink_to('/usr/lib/systemd/user/ydotool.service')

    gnupg = home / '.gnupg'
    gnupg.mkdir(mode=0o700, exist_ok=True)
    agent_conf = gnupg / 'gpg-agent.conf'
    agent = agent_conf.read_text() if agent_conf.exists() else ''
    if 'enable-ssh-support' not in agent.splitlines():
        write(agent_conf, agent.rstrip() + '\nenable-ssh-support\n')

    write(home / '.config/fontconfig/conf.d/60-soltros.conf', '''<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<fontconfig>
 <alias><family>sans-serif</family><prefer><family>Inter</family><family>Noto Sans</family><family>DejaVu Sans</family></prefer></alias>
 <alias><family>serif</family><prefer><family>Noto Serif</family><family>DejaVu Serif</family></prefer></alias>
 <alias><family>monospace</family><prefer><family>Roboto Mono</family><family>Symbols Nerd Font</family><family>Hack</family><family>DejaVu Sans Mono</family></prefer></alias>
 <match target="pattern"><edit name="rgba" mode="assign"><const>rgb</const></edit><edit name="hintstyle" mode="assign"><const>hintslight</const></edit></match>
</fontconfig>
''')

    if desktop == 'plasma':
        kde_source = Path('/usr/share/soltros/themes/kde')
        if kde_source.exists():
            kde_work = home / '.cache/arch-post-installer/kde'
            shutil.copytree(kde_source, kde_work, dirs_exist_ok=True)
            subprocess.run(['bash', 'install.sh', '-q', '-n', '1', '13', '1', 'auto'], cwd=kde_work, check=True)
        write(home / '.config/systemd/user/soltros-desktop.service', f'''[Unit]
Description=Apply Soltros Plasma desktop settings
After=graphical-session.target
PartOf=graphical-session.target
[Service]
Type=oneshot
ExecStart=/bin/bash "{base}/plasma-settings.sh"
[Install]
WantedBy=graphical-session.target
''')
        applet = base / 'chatgpt-plasmoid'
        subprocess.run(['bash', str(applet / 'install.sh')], check=True)
        subprocess.run(['bash', str(base / 'plasma-settings.sh')], check=True)
    elif desktop == 'gnome':
        if shutil.which('gsettings'):
            for key, val in [
                ('gtk-theme', 'catppuccin-mocha-blue-standard'),
                ('cursor-theme', 'catppuccin-mocha-dark-cursors'),
                ('icon-theme', 'Papirus-Dark'),
                ('color-scheme', 'prefer-dark'),
            ]:
                subprocess.run(['gsettings', 'set', 'org.gnome.desktop.interface', key, val], check=False)
        if shutil.which('gnome-extensions'):
            subprocess.run(['gnome-extensions', 'enable', 'quick-settings-tray@soltros'], check=False)
    elif desktop == 'hyprland':
        hypr_conf = home / '.config/hypr/hyprland.conf'
        if not hypr_conf.exists():
            write(hypr_conf, '''# Soltros starter Hyprland configuration
monitor=,preferred,auto,1
exec-once = waybar
exec-once = mako
exec-once = /usr/lib/polkit-kde-authentication-agent-1
$terminal = kitty
$menu = wofi --show drun
bind = SUPER, Return, exec, $terminal
bind = SUPER, D, exec, $menu
bind = SUPER, Q, killactive,
bind = SUPER, M, exit,
''')
    elif desktop == 'sway':
        sway_conf = home / '.config/sway/config'
        if not sway_conf.exists():
            write(sway_conf, '''# Soltros starter Sway configuration
set $mod Mod4
set $term kitty
set $menu wofi --show drun
exec waybar
exec mako
exec /usr/lib/polkit-kde-authentication-agent-1
bindsym $mod+Return exec $term
bindsym $mod+d exec $menu
bindsym $mod+Shift+q kill
bindsym $mod+Shift+e exit
''')

    subprocess.run(['fc-cache', '-f'], check=True)
    print(f'Desktop settings ({desktop}) installed. Backups:', backup)


if __name__ == '__main__':
    args = parse_args()
    install(Path(args.root).resolve(), Path.home(), desktop=args.desktop)
