#!/usr/bin/env python3
import os
import platform
import subprocess
import sys


def build_app():
    """Build application for different operating systems"""

    print("Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller", "pyperclip"])

    system = platform.system()
    app_name = "SeedGenerator"

    cmd = ['pyinstaller', '--onefile', '--windowed', '--name', app_name]

    icon_added = False
    if system == "Windows":
        cmd.extend(['--distpath', 'dist/Windows'])
        if os.path.exists('icon.ico'):
            cmd.extend(['--icon', 'icon.ico'])
            icon_added = True
    elif system == "Darwin":
        cmd.extend(['--distpath', 'dist/MacOS'])
        if os.path.exists('icon.icns'):
            cmd.extend(['--icon', 'icon.icns'])
            icon_added = True
    elif system == "Linux":
        cmd.extend(['--distpath', 'dist/Linux'])
        if os.path.exists('icon.icns'):
            cmd.extend(['--icon', 'icon.icns'])
            icon_added = True

    if system == "Darwin":
        cmd.extend(['--osx-bundle-identifier', 'com.collectgroup.seedgenerator'])

    cmd.append('seed-generation.py')

    print(f"Building for {system}...")
    if icon_added:
        print(f"Using icon: {'icon.ico' if system == 'Windows' else 'icon.icns'}")

    subprocess.run(cmd)

    print(f"\n✅ Build completed!")
    print(f"Check 'dist' folder for: {app_name}{'.exe' if system == 'Windows' else ''}")


if __name__ == "__main__":
    build_app()