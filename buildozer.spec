[app]

title = Golden Dragon Kill Critic
package.name = goldendragonkillcritic
package.domain = org.goldendragon

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,webp,json,txt
source.exclude_dirs = bin,__pycache__

version = 1.0.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.archs = arm64-v8a
android.minapi = 23
android.api = 35

android.permissions = INTERNET

[buildozer]

log_level = 2
warn_on_root = 1
