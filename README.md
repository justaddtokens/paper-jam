# Paper Jam

**[Play in your browser](https://justaddtokens.github.io/paper-jam/)** · [Download for Windows x64](https://github.com/justaddtokens/paper-jam/releases/latest/download/Paper-Jam-Windows-x64.zip) · [Release notes](https://github.com/justaddtokens/paper-jam/releases/latest)

A tiny papercraft mech has one job. Keep 195 orange viruses off the workstation. They pour through the far door, leap between chairs, scramble up open drawers and climb the USB cables on both sides of your desk.

![A mech fires its Gatling gun at orange starbursts rushing up the drawers in a sunlit home office](docs/gameplay.png)

## Play

Use a desktop keyboard and mouse. In a WebGL 2 browser, wait for the office to appear and click to start. On Windows, extract the entire ZIP and open **PaperJam.exe**. Keep **PaperJam.pck** beside it. The unsigned Windows build runs offline and includes the engine.

| Control | Action |
| --- | --- |
| Mouse | Aim |
| Hold left mouse button | Fire the Gatling gun at 24 rounds per second |
| Right mouse button | Launch a homing missile |
| W A S D | Move around the desktop |
| Esc | Pause, then click to resume |
| R | Restart at wave one |
| M | Return to the title screen |
| H | Toggle the interface |

You have eight shield segments and three waves to survive. Each virus that gets through takes one segment. Missiles recharge one at a time. Try firing one into a crowd at the door, then sweep the drawers with the Gatling gun while it recharges.

## Run from source

Open `godot/project.godot` in Godot 4.7 stable and press F5. The models are included. The game has no external plug-ins or online services.

To import and test from the repository root with Godot on your path, run

```sh
godot --headless --path godot --editor --import --quit
godot --headless --path godot --fixed-fps 60 --quit-after 240 -- --smoke-test
```

The test checks the camera and movement bounds, all seven routes, both weapons, restart, shield loss and a complete three-wave defense with automated aim.

To export, install the matching Godot 4.7 stable export templates and create the folders `dist/windows` and `dist/web`. Then run

```sh
godot --headless --path godot --export-release Windows
godot --headless --path godot --export-release Web
```

Serve the web folder over HTTP or HTTPS. The web preset uses single-threaded WebAssembly and the Compatibility renderer. The Windows preset uses Forward+. Include [the engine notices](THIRD_PARTY_NOTICES.txt) with both builds.

## Project map

- [Game loop](godot/main.gd) handles aiming, weapons, waves and synthesized sound.
- [Office routes](godot/office_world.gd) defines the seven paths from the door to the desk.
- [HUD](godot/hud.gd) draws the shield, missiles and wave counters.
- [Models](godot/models) contains the ready-to-use GLBs. One unit represents 10 cm.
- [Blender scripts](source) generate the cardstock geometry. To regenerate the fighter and missile, then the large office and enemies, run the commands below in order. These overwrite generated model files. The first pass also generates an unused small study.

```sh
blender -b --factory-startup --python-exit-code 1 --python source/build.py -- export
blender -b --factory-startup --python-exit-code 1 --python source/build.py -- siege save export
```

## Credits

Game concept by [justaddtokens](https://github.com/justaddtokens). Built with Blender 5.2 and Godot 4.7. The three virus variants use a silhouette traced from the supplied Claude icon. This independent project is unaffiliated with Anthropic. [Godot and third-party notices](THIRD_PARTY_NOTICES.txt).
