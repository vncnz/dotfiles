# dotfiles

A simple repository for my dotfiles

# How to use stow

```
cd ~/Repositories/dotfiles/
stow -t ~ .
```

# Other packages used

(Deprecated if between brackets)
|source | name                     | description
|-------|--------------------------|-------------
|pacman | niri                     | scrollable-tiling Wayland compositor
|pacman | stow                     | Dotfiles management
|pacman | nemo                     | File explorer
|pacman | zip                      | for archive management in command line
|pacman | brightnessctl            | brightness management
|       | (eww)                    | used by the infobar on the bottom of the screen
|pacman | fuzzel                   | launcher (used as backup)
|       | (iwmenu)                 | network management
|pacman | jq                       | json parser for bash
|pacman | ttf-nerd-fonts-symbols*  | icons
|AUR    | googledot-cursor-theme   | a cursor theme
|pacman | pipewire-pulse           | audio ctrl (for pactl command)
|pacman | playerctl                | audio info and ctrl
|       | (swaybg)                 | wallpaper
|       | (swaync)                 | notification center
|pacman | swaylock                 | lock screen
|pacman | pika-backup              | backup system
|pacman | wl-clipboard             | for wl-copy in pipeline with cmds
|pacman | iwd impala               | for wireless management through a TUI
|------ | nmtui                    | for wireless management through a TUI
|pacman | bluetui                  | for bluetooth management through a TUI
|AUR    | tray-tui                 | for tray usage through a TUI
|pacman | diskonaut                | for disk usage through a TUI
|pacman | gdu                      | for disk usage
|pacman | lf                       | for file exploring through a TUI
|pacman | (texlive-luatex)         | latex
|pacman | power-profiles-daemon    | Power management
|AUR    | (matugen)                | generate colors for wallpaper
|pacman | (python-ignis)           | Alternative for quickshell/eww, swaync, swaybg
|pacman | awww                     | Wallpaper manager with nice transition
|AUR    | (wob)                    | Lightweight overlay bar for volume and brightness
|pacman | termdown                 | An utility for timers and countdowns
|AUR    | niri-screen-time-git     | Tracks time spent on applications
|pacman | btop                     | htop alternative
|pacman | tig                      | Git log viewer TUI
|pacman | (entr)                   | File watcher that re-exec cmd on file updates
|pacman | bandwhich                | Network monitor
|pacman | bat                      | Quick text file viewer in terminal with syntx highlighting
|pacman | dictd                    | Dictionary lookup in the terminal
|       | exiftool                 | Read and write meta information in file
|AUR    | unipicker                | Find an unicode character (emojis included) through fzf or custom dmenu-like program
|pacman | progress                 | Displays the percentage of copied data of running basic commands like cp, mv, dd, zip and so on
|AUR    | kmp3-git                 | Just a light mp3 player for my local music library
|AUR    | numr                     | A text calculator for natural language expressions with a vim-style TUI

# Currently in use on my screen:
- niri (Window manager)
- ~~ignis (Resources information, notifications, time, optional wallpaper)~~
- [Heimdallr](https://github.com/vncnz/heimdallr), a project of mine, as desktop-shell and notification manager
- awww (for wallpaper management)
- ~~wob (Audio and brightness bar visible briefly on changes)~~ Now integrated in Heimdallr
- [Skoll](https://github.com/vncnz/skoll_v2) (a project of mine) and [Fenrir](https://github.com/vncnz/fenrir) (same) as GUI and TUI launchers

## Screenshots

(Screenshots to be updated!)

Heimdallr, with one resource alarm (network), battery is charging (almost full):
![heimdallr](./screenshots/heimdallr.png)

Skoll (the GUI launcher):
![heimdallr](./screenshots/skoll.png)

Heimdallr, neofetch and fenrir (the TUI launcher) on kitty, one resource alarm (wlan):
![heimdallr, fenrir and neofetch](./screenshots/fenrir_and_neofetch.png)


Heimdallr showing a notification:
![heimdallr notification](./screenshots/heimdallr_notification.png)

# Some tips
- ```find /usr/share/icons ~/.local/share/icons ~/.icons -type d -name "cursors"``` lists all cursors installed in my system

# Next steps
- better theme using / color computing
- show song info / lyrics in overpression?
