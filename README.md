# Phone Sim

A phone for Ren'Py games. The player holds a working phone: WhatsHup chats, the InstaGab
feed with private messages, calls, wallpapers and a gallery, a clock and a battery. There
is a tablet for full-screen video, and counters that let choices change the story.

It is built so that other writers can use it in their own games without touching the engine.

## Try it

1. Put this folder in your Ren'Py projects folder.
2. Open the Ren'Py launcher, choose the project and press **Launch Project**.
3. A new game opens a menu of nine examples, and a sample game. Play one, then open its file
   to see how it was written.

Made with Ren'Py 8.5.2.

## Where things are

| Folder | What it is for |
|---|---|
| `game/writer/story/` | Your story. The nine examples are in `examples/`, and a small game built the proper way is in `sample_game/` |
| `game/writer/cast/` | One folder for each character: pictures, phone and InstaGab page |
| `game/writer/settings/` | Names, relationships, counters and the look of the phone |
| `game/writer/media/` | Backgrounds and wallpapers |
| `game/engine/` | The phone and tablet themselves. Writers don't change anything here |
| `manuals/` | Eight short writer's guides, one for each part |
| `docs/Game_Feature_Spec.md` | The feature spec |
| `licences/` | Licence notes for pictures made by others |

To start your own story instead of the examples, follow `manuals/Building_a_Day_Writers_Guide.pdf`.

## What is not here

Compiled files (`.rpyc`), saves, the cache, logs and backups. Ren'Py makes the ones it needs
when the game starts.

## The earlier version

Phone Sim (called OfficeChat at first) replaces the Temptations game that was here before. That version is still in this
repository's history, up to commit `3d9b1a6`.
