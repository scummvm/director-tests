Transitions A-P: Demonstration of transitions. https://youtu.be/xr030e0eQhw

`press-shapes`: which part of a pressed shape is inverted, and which script runs when the button is released on another sprite. The length of the bar is the number of the sprite whose script ran.

Transitions S-Z: Demonstration of transitions. https://youtu.be/QPkFa0WkTbI

qd-sq1-color1: color for QD squares

qd-sq1-color2: different color for QD squares

sev-Frames: frames indexing and looping

text-colour madness: text bg/fg color

text-colour madness1: text bg/fg color

text-colour madness2: text bg/gf color

transcol.bin: reverse ink color for 8-bit

autohilite-d3: non-autohilite sprite on the left, autohilite sprite on the right.

autohilite-matte-d3: non-matte sprite on the left, matte sprite on the right. non-matte should not autohilite, matte should autohilite.

autohilite-moveable-d3: moveable sprite on the left, non-moveable sprite on the right. moveable should not autohilite, non-moveable should autohilite.

D3.1-BITD-Test: movie having a 32bpp BITD sprite with 2 red blobs. It must render correctly.

castNum-puppets-setloc-moveable-d3: play with buttons and see the stats for configuration.

1bpp-inktest-1: various ink types in 1bpp

1bpp-inktest-2: various ink types in 1bpp

puppet-color.bin: the colors of sprites in empty channels before and after puppetSprite

`picture-border.dir`: a bitmap loses the white border of a picture set by Lingo

`sprite-hit.dir`: whether `rollOver`, `constrainH`, `constrainV` and `the constraint` use the set or the drawn place of a sprite

`trails-text.bin`: a text drawn with trails stays if the trails are off again before the next update

`puppet-release.bin`: the members of sprites after puppetSprite n, 0, when the movie plays on, goes on and repeats a frame

`update-looks.bin`: colors and inks of sprites on the stage, shown by `updateStage`

`trails-switch.bin`: trails switched on and off for sprites which are already on the stage

`change-area.bin`: a picture left on the stage and transitions of the changing area

`put-cast.bin`: `put x into cast n` sets the text of the member

`field-redraw.bin`: What a script changes in a field shows at once, moved sprites wait for updateStage

`tempo.dir`: puppetTempo against the tempo channel: next frames, loops, jumps, delays and special values

`tempo-long.dir`: Which tempos count when a jump skips them, in a score of 130 frames

`start-movie.dir`: startMovie waits 2 seconds, the first frame is on the stage already

`start-movie-again.dir`: goes to itself with `go to movie` and starts anew then

`line-slopes`: slanted lines with pens of 1 to 4 pixels and five slopes, below two crossing lines with the ink Reverse. QuickDraw fills each row between two edges, this is not Bresenham's line.

`pattern-numbers`: rectangles with the patterns 0 to 255, below other shapes with the pattern 65. Numbers above 64 are black.

`immediate-sprites`: two shapes with `the immediate` (left and right) and a gray one. The length of the bar is the part of the score. The press runs the script and the release does nothing, but a release over an immediate sprite runs its script if another one was pressed.

`typed-text`: an editable field with two lines and a gray button. If exactly both lines are selected, the button goes to part 2, `the selection` contains the line end. Selecting goes on outside of the field, and a press elsewhere keeps the selection. In part 2 the typed text wraps to a second line, which has to be visible.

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

`field-height`: three fields without and with frames, whose height in the file and in the score does not fit their four lines. Every text is shown completely, unlike in Director 2

`panel-windows`: two windows of the XObjects `Window` and `Panel` with all kinds of controls. The field on the Stage lists what their handlers get, the newest line first; a key goes to the script for `keyDown`

`object-equality`: factory objects compared with each other, their factory, numbers and texts. Each line of the text is the result of one script

`value-errors.bin`: Values of texts which end in the middle of an expression

`kept-trails.bin`: picture left with trails on top of a puppet, which is not drawn again in the next frames

`release-over-sprite.bin`: button pressed on one of four sprites or on the stage and let go on another: who gets mouseUp, and which part of a score script runs

`text-values.bin`: 57 values of text comparison, and/or/not, offset(), sqrt() and the time code with drop frame

`picture-members.dir`: members with QuickDraw pictures, with all inks, colors and sizes

`do-variables.bin`: which variables `do` and `value` read and change

`oval-sizes.dir`: ovals and round rectangles of different sizes, filled and as outlines

`shape-borders.dir`: filled ovals, round and plain rectangles with borders and patterns

`shape-castNum.dir`: castNum, pattern, type and stretch of shapes without a member

`puppet-types.dir`: the type of puppets in empty channels, set before and after castNum

`picture-with-field.dir`: A new picture of a member shows at once, together with a field changed before

`play-return.dir`: The frame `play done` returns to, for `play` in `enterFrame`, `idle` and `exitFrame`

`transition-types.bin`: plays the 52 types of score transitions, one after the other

`menu-bar-overflow`: a menu bar with more titles than fit

`menu-long-title`: a menu with a title which is wider than the screen

`menu-long-items`: menus with long words, and with 60 rows

`short-loops.dir`: which sounds with loops of 1, 2 and 3 frames still play after 1.5 seconds

`score-sound-short-loop.dir`: a sound of the score whose loop has a single frame, it plays once

`score-sound-stop.dir`: a sound of the score after `sound stop`

`wait-idle.dir`: `idle`, frame and mouse events while the tempo channel or `delay` waits, and `go` during that; it writes the half seconds and the number of `idle` (0, 1 or n) before each event

`idle-time.dir`: `idle` always goes to frame 3, with 60 or 15 frames a second and a slow stepMovie: held there or not

`frame-hook.dir`: when the perFrameHook is called, with the actorList, `updateStage` and a transition
