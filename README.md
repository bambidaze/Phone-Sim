# Temptations (Ren'Py phone sim)

This is the working copy of the Temptations game: a Ren'Py visual novel built around an
imaginary phone (WhatsHup chats, InstaGab feed, calls, gallery, videos) plus a tablet and
live-action scenes. The phone system is also being developed as a reusable template that
other creators can buy and use.

## What's in here

- `game/` is the Ren'Py game folder, exactly as on the master laptop copy.
  - `game/phone/` holds the phone screens and engine code.
  - `game/tablet/` holds the tablet screens.
  - `game/writer/settings/` holds the settings a writer edits (characters, paths, counters, time periods).
  - `game/writer/story/` holds the story itself: days, chats, InstaGab profiles, relief scenes.
  - `game/writer/media/` holds the images and videos the story uses.
  - `game/tl/` holds the translations.
  - `game/Manual- Read this/` holds the PDF manual.
- `docs/Game_Feature_Spec.md` is the feature spec for the phone, tablet and live action.

## What's deliberately not here

Compiled Ren'Py files (`.rpyc`), the `cache` and `saves` folders, `log.txt`,
`traceback.txt` and zip backups. Ren'Py rebuilds the compiled files the next time the game
runs, and saves stay on your own machine.

## How to run it

Copy the `game` folder into a Ren'Py project folder (or point the Ren'Py launcher at a
folder that contains it) and press Launch.

## Versions

The tag `v0.1-baseline` marks the first saved version, taken from the laptop master copy
on 5 December 2026. Any later change can be compared with it, or rolled back to it.
