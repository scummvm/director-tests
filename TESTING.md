# Regression tests

`run_tests.py` plays the movies listed in `tests.ini` in ScummVM without a window and compares their
pictures, or the text they write, with the files in `reference`. Run it before and after a change of the
Director engine.

## Requirements

- Python 3.7 or later, nothing else to install. macOS (tried) or Linux (not tried yet).
- ScummVM with the Director engine and the event recorder:

  ```sh
  ./configure --disable-all-engines --enable-engine=director --enable-eventrecorder
  make -j8
  ```

  A playback which never ends in movies with `repeat while the ticks < t` means that the event recorder
  is too old ("RECORDER: Do not hang in loops which wait for the time").
  The references belong to a version with the commit "DIRECTOR: Draw lines on the Mac like
  QuickDraw" or later. An older one fails in some tests.
- Its source code: the tests use `devtools/event_recorder_tool.py` and `dists/engine-data` (fonts).

## Running

```sh
python3 run_tests.py ~/scummvm/scummvm                      # all tests
python3 run_tests.py ~/scummvm/scummvm D1-mac field-box     # tests with one of these texts in their name
python3 run_tests.py ~/build/scummvm --source ~/scummvm     # built outside of the source code
python3 run_tests.py ~/scummvm/scummvm --list
```

The exit code is 0 if all tests are the same as their references. For a failed test it prints the size and
the place of the difference, or a `diff` command for texts:

```
FAILED D1-mac/mask-ink: .../out/D1-mac/mask-ink/shots/3.png: 14 pixels differ, from (38, 40) to (47, 41)
```

The folder `out/<test>` has the pictures (`shots`), the text (`text.txt`) and the output of ScummVM
(`log.txt`). Compare the pictures there with `reference/<folder>/<movie>-<n>.png`.

A different result is not always an error: a change can also bring ScummVM closer to the original. Look at
the original before you decide, and then update the reference (see below).

### How it works

Nothing depends on the speed of the computer: the program writes a file for the event recorder whose clock
runs regularly, puts input and pictures into it, and ScummVM plays that file as fast as it can. Random
numbers always start with the same seed. The same ScummVM makes the same pictures in every run.

## Comparing two versions of ScummVM

Changes in movies which have no reference, or whose reference is not up to date, can be found like this:

```sh
python3 run_tests.py old/scummvm --source ~/scummvm --reference /some/folder --update
python3 run_tests.py new/scummvm --source ~/scummvm --reference /some/folder
```

## Adding a test

1. **Make a small movie** in the version of Director in question, for one behaviour only. Do not use parts
   of commercial titles. A movie for several versions has the same name in each folder (`D3-mac`,
   `D4-mac`, ...). Mac files are kept as MacBinary, because git does not store resource forks.
2. **Show the result**, in one of two ways:
   - As text, if it can be expressed in values: write it with `put`. Every line which begins with `-- `
     in the output of ScummVM counts. Write values that do not depend on the speed (no `the ticks`), and
     quit or stop at the end.
   - As a picture. It should stand still for about a second around the moment of the picture, so that
     a small change of the timing does not look like a wrong picture.
3. **Play it in the original** and note what it does. This is the point of the test: a reference which
   was only made with ScummVM shows that something has changed, but not what is right.
4. **Describe it** in the `README.md` of its folder, and in the commit message with the versions of
   Director you have used.
5. **Add it to `tests.ini`:**

   ```ini
   [mask-ink]
   folders = D1-mac
   pictures = 1 1.6 2.2 2.8
   checked = Director 1.0, 2.0.1, 3.1.3, 4.0.4
   ```

   | key | |
   |---|---|
   | `[name]` | name of the movie. `[name : variant]` for a second test with the same movie. `[folder/name]`: the whole folder belongs to the movie |
   | `folders` | folders which have the movie. They also tell version and platform |
   | `pictures` | seconds at which pictures are taken. Without it the text is compared |
   | `text` | `yes`: compare the text too |
   | `seconds` | how long the movie plays (without pictures: 16) |
   | `seed` | `movie`: the randomSeed set by the movie counts, otherwise it is always 1 |
   | `truecolor` | `yes`: in 32-bit colors instead of 256, since Director 10 |
   | `desktop` | `yes`: with the desktop around the stage (1024 x 768), for windows beside the stage |
   | `input` | mouse and keys, see below |
   | `files` | other files which the movie needs, separated by commas. Folders which do not have one play without it |
   | `version` | another version than the one of the folder, for example 310 |
   | `platform` | `win` or `mac`: play it like the other one than the folder says |
   | `language` | language of the system, `ja` for Japanese movies |
   | `checked` | versions of Director in which the reference was compared with the original. Without it nobody has done so |
   | `differs` | what these versions do differently: the reference is known to be wrong there |

6. **Make the reference** and look at it:

   ```sh
   python3 run_tests.py ~/scummvm/scummvm D1-mac/mask-ink --update
   ```

7. Run the test some more times, it has to pass every time. Commit movie, entry and reference together.

### Input

One command per line, with the time in seconds:

```ini
input =
	1 move 100 80
	1.5 click 100 80
	3 down 40 40
	3.5 move 200 100
	4 up 200 100
	5 key x
	6 key ctrl+.
```

`devtools/event_recorder_tool.py` in the source code of ScummVM describes all commands. Leave some tenths
of a second between them, and about a second before the next picture.

## Updating references

`--update` overwrites the references of the selected tests. Always select them by name, look at the new
pictures (`git diff --stat`, then an image viewer), and explain in the commit message why the new ones are
right.

## Tests which are known to fail in themselves

The references show what ScummVM does now, not always what is right:

- Some movies of `D4-unit` report `[FAIL]` in their text (`grep -c FAIL reference/D4-unit/*`).
- `differs` in `tests.ini` tells what is known to be different in the original.
- Tests without `checked` were not compared with the original for this list.

If a change repairs one of them, update its reference.

## What the tests do not cover

- Sound. The movies are played without a sound device, and nothing checks what they would play.
- Speed: pictures are taken at fixed moments, so only large changes of the timing are seen.
- Movies which need a disk change, a network or a dialog.
- Movies which never stand still, or whose text depends on the date or on random things: `D3-mac/sev-Frames`,
  `D4-mac/puppetSprite-test`, `D4-win/SOFT1.DXR`, `D4-unit/T_LING01.DIR`. `D5-win/switch_movie_test.dir` shows nothing.
