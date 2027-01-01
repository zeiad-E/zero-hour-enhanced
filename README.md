# Zero Hour Enhanced

Modernising *Command & Conquer Generals: Zero Hour* (2003): better looking vehicles, maps and water, bigger armies,
faster path search, and later new buildings, weapons and countries. It must stay light enough for weak PCs.

مشروع لتحديث لعبة Generals Zero Hour: شكل أحسن ومميزات أكتر، من غير ما اللعبة تتقل على الأجهزة الضعيفة.

![USA vehicles, original on the left and new on the right](docs/look-proposals/9-us-before-after.png)

The roadmap (Arabic): [docs/PLAN.md](docs/PLAN.md), with pictures in [Zero-Hour-Plan.pdf](docs/plan/Zero-Hour-Plan.pdf).

## What is here

| Folder | Contents |
|---|---|
| `GeneralsGameCode/` | The engine: [TheSuperHackers/GeneralsGameCode](https://github.com/TheSuperHackers/GeneralsGameCode) at `0d04fe3da` plus our changes. The first commit is the untouched source, so `git diff d92022ce6 -- GeneralsGameCode` shows everything we changed. |
| `tools/vehicles/new/` | The new vehicles, written as Python for Blender, and the exporter to the game's W3D format |
| `tools/maps/` | Tools that make larger maps, relief and themes |
| `tools/perf/` | Speed measurement, replay checks and pictures from inside the game |
| `docs/` | Plan, designs, before and after pictures |
| `play/` | Scripts that start the game |

## What is not here

No files of the original game, and no models, textures or maps made from them. They belong to Electronic Arts.
You need your own copy of the game; the tools read its archives and build the new files on your PC.

## Build

Windows, Visual Studio Build Tools with C++ (x86), CMake: run `tools/build/build.cmd`.
Paths to the game in the scripts point to `D:\Game\...`; change them to yours.

## Licence

GPL v3 with EA's additional terms, see [LICENSE.md](GeneralsGameCode/LICENSE.md). The engine was released by Electronic Arts and is
maintained by TheSuperHackers and contributors. This is a fan project, not endorsed by or connected with Electronic Arts.
