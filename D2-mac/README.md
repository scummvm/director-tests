autohilite-matte-d2: non-matte sprite on the left, matte sprite on the right. non-matte should not autohilite, matte should autohilite.

castNum-puppets-setloc-moveable-d2: play with buttons and see the stats for configuration.

`press-shapes`: which part of a pressed shape is inverted, and which script runs when the button is released on another sprite. The length of the bar is the number of the sprite whose script ran.

puppet-color.bin: the colors of sprites in empty channels before and after puppetSprite

`sprite-hit.dir`: whether `rollOver`, `constrainH`, `constrainV` and `the constraint` use the set or the drawn place of a sprite

`puppet-release.bin`: the members of sprites after puppetSprite n, 0, when the movie plays on, goes on and repeats a frame

`update-looks.bin`: colors and inks of sprites on the stage, shown by `updateStage`

`change-area.bin`: a picture left on the stage and transitions of the changing area

`put-cast.bin`: `put x into cast n` sets the text of the member

`field-redraw.bin`: What a script changes in a field shows at once, moved sprites wait for updateStage

`tempo.dir`: puppetTempo against the tempo channel: next frames, loops, jumps, delays and special values

`overview/Overview`: an overview document. It shows a movie (`Stage`), another one with a wipe (`Clip`), a bullet chart and the accelerator file `Bars`. Director 1 plays it too, but not the accelerator file.

line-slopes: slanted lines with pens of 1 to 4 pixels and five slopes, below two crossing lines with the ink Reverse. QuickDraw fills each row between two edges, this is not Bresenham's line.

`pattern-numbers`: rectangles with the patterns 0 to 255, below other shapes with the pattern 65. Numbers above 64 are black.

`immediate-sprites`: two shapes with `the immediate` (left and right) and a gray one. The length of the bar is the part of the score. The press runs the script and the release does nothing, but a release over an immediate sprite runs its script if another one was pressed.

`typed-text`: an editable field with two lines and a gray button. If exactly both lines are selected, the button goes to part 2, `the selection` contains the line end. Selecting goes on outside of the field, and a press elsewhere keeps the selection. In part 2 the typed text wraps to a second line, which Director 2 does not show.

`play-accel/Options`: `playAccel` with the accelerator movie `Boxes.mma`: twice; until a click, which then runs the script of the gray sprite (part 3); until a click, which is dropped (part 4); until the mouse leaves the left half (part 5); without an update, so that its last picture stays. The length of the bar is the part of the score. The original only plays it on a monitor with the same number of colours, so the first frame sets `the colorDepth`.

`play-accel/Keys`: `playAccel` with `loop` takes all keys. Press a letter, then Command-period: the animation ends, the bar has length 2, and the script for keys has not run. The next letter runs it (3).

`play-accel/Sizes`: `playAccel` with files of other sizes than the Stage: a small one, one with a position of its own (64, 40), one larger than the Stage, and one with transitions. The Stage is hidden, each of them is in the middle of the screen; the position is not used.

`button-transition`: a click on the gray shape (ink Matte, inverted while pressed) starts a transition of the changing area. The shape is no part of the area, so the trail next to it stays.

`still-transition`: the same, but nothing changes when the transition starts. It covers the entire stage then, and the trail is wiped.

`button-palette`: two buttons, one switches to the palette NTSC, the other to Metallic. NTSC has a second black before the last colour, which is another colour in Metallic: the text of the clicked button stays black. Needs a monitor with 256 colours.

`checkbox-access`: the first bar is the part, `the checkBoxAccess` 0, 1 and 2. The other bars are right while the hilite of check box, radio button and push button is on. Click each button twice, then the gray field for the next part: 0 flips the hilite, 1 only switches it on, 2 changes nothing.

`keep-settings`: play `first`, it goes to `second` after 2 seconds. That shows the settings which the first movie made: all bars are in the middle, because check box and timeout settings and `the timer` stay in the next movie.

`drag-at-rest`: hold the gray square and keep the mouse still. The bar is the part, 2 seconds each: 1 the square is limited to a narrow rectangle, which can not be seen, 2 the rectangle gets wider and the square follows to the mouse, 3 a script puts it to the left once, it goes back to the mouse at once. After the release it stays where it is.

`text-styles`: all letters in Chicago (above) and Geneva, underlined, outlined, shadowed and outlined with a shadow. The outline of a line is one row lower than plain text, the shadow has no gaps and the underline stops around the parts of letters below it.

`more-styles`: the same with bold underlined, italic underlined, italic outlined and italic shadowed text.

`immediate-buttons`: a check box, a radio button and a push button, all with `the immediate` on. The bars are right while the hilite of check box, radio button and push button is on. It changes when the button is pressed, the release does nothing, and a held button does not look pressed.

`menus`: own menus with a command key, a disabled item, a line, a check mark and all styles. The length of the bar is the item whose script has run: 2 `About`, 3 `Plain`, 4 `Off` (disabled, never runs), 5 `Checked`, 6 `Bold`, 7 `Both`.

`menu-marks`: marks at odd places in the items of menus: they count anywhere in the text. Text before the first menu is ignored, empty lines are empty items, and items which only have marks do not appear. `No script` and the lines do nothing (bar: 3 after `Third`, 4 after `Fourth`).

`popup-menu`: a pop-up menu of the XObject `PopMenu` with marks, opened by a click. Marks count anywhere in the text, an empty line is no item, and marks without a text belong to the next item. The length of the bar is the number of the chosen item + 1.

`menu-icons`: icons in the menu bar, given by `^` in the text: with a style, a key and a tick, disabled, and one that does not exist but keeps its place. Only the drawn part of an icon counts, it is centered (the triangle has an empty row at the top).

`list-modes`: the list dialog of the XCMD `DoList` with its three modes: one item, separate items (Shift adds, Command switches) and a range. A click opens it, the line below shows the result. `XCMDGlue stack` only has the name of the XCMD, ScummVM brings the rest

`field-height`: three fields without and with frames, whose height in the file and in the score does not fit their four lines. Director 2 cuts off what is below the height in the file. After Lingo has set a text the field is as high as the first text, whatever is set

`cd-player`: the XObject `AppleAudioCD` with a disc of three tracks (`track01.mp3` to `track03.mp3`: 4, 3 and 2 seconds): play, pause twice, the next and the previous track, a segment, a time, stop, a wrong time, eject. `CD-ROM XObj` only has the name of the XObject, ScummVM brings the rest

`cd-scan`: fast forward and rewind with `AppleAudioCD`, the same disc: forward to its end, back to its start and playing on, stop, eject. Nothing happens without a disc.

`panel-windows`: two windows of the XObjects `Window` and `Panel` with all kinds of controls. The field on the Stage lists what their handlers get, the newest line first; a key goes to the script for `keyDown`

`value-errors.bin`: Values of texts which end in the middle of an expression

`do-variables.bin`: which variables `do` and `value` read and change
