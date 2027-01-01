`picture-border.dir`: a bitmap loses the white border of a picture set by Lingo

`sprite-hit.dir`: whether `rollOver`, `constrainH`, `constrainV` and `the constraint` use the set or the drawn place of a sprite

`puppet-release.dir`: the members of sprites after puppetSprite n, 0, when the movie plays on, goes on and repeats a frame

`update-looks.dir`: colors and inks of sprites on the stage, shown by `updateStage`

`trails-switch.dir`: trails switched on and off for sprites which are already on the stage

`change-area.dir`: a picture left on the stage and transitions of the changing area

`field-redraw.dir`: What a script changes in a field shows at once, moved sprites wait for updateStage

`idle-move.dir`: Writing to a field does not draw the other sprites which were moved before

`tempo.dir`: puppetTempo against the tempo channel: next frames, loops, jumps, delays and special values

`tempo-long.dir`: Which tempos count when a jump skips them, in a score of 130 frames

`stretched-loop.dir`: A film loop of stretched bitmaps, in its own size and stretched

`start-movie.dir`: startMovie waits 2 seconds, the first frame is on the stage already

`start-movie-again.dir`: goes to itself with `go to movie` and starts anew then

`window-file-again.dir`: sets `the fileName of window` to the movie which the window has already

`new-types.dir`: a member of each type made by `new()`, its type and some defaults, limits of transitions, and the numbers for errors

`save-movie.dir`: changes and makes members and records frames, saves itself as `saved.dir` with `saveMovie`, goes there and writes what it finds; the field "log" of `log.dir` has the same text except the list of the members. With `gPart = 3` in the Message window it does nothing. Without the recording in D6, because Director 6.0 crashes when `startMovie` records

`float-constants.dir`: compares numbers from text with constants of the script and small sums, which shows how exact numbers are kept

`object-equality.dir`: factory objects compared with each other, their factory, numbers and texts. Each line of the text is the result of one script

`sound-loops.dir`: which looped sounds with missing or wrong loop points still play after 1.5 seconds, as text on the stage

`blend-values.dir`: the values which `the blend of sprite` tells after each one from 0 to 100, 150 and -5 was set, as text on the stage

`kept-trails.dir`: picture left with trails on top of a puppet, which is not drawn again in the next frames

`last-chunk.dir`: deletes the last char, word, item and line of a text, and asks for the result of a function and of a command

`release-over-sprite.dir`: button pressed on one of four sprites or on the stage and let go on another: who gets mouseUp

`release-outdated-lingo.dir`: the same as release-over-sprite.dir in a movie with the flag for outdated Lingo: mouseUp never reaches the frame

`text-values.dir`: 57 values of text comparison, and/or/not, offset(), sqrt() and the time code with drop frame

`marker-jumps.dir`: markers at frames 5, 10 and 15; marker(), go loop, go next and go previous from different frames

`marker-jumps-none.dir`: the same as marker-jumps.dir without markers: every jump goes to frame 1

`rich-text-frames.dir`: rich text in the frame types adjust to fit, scrolling (with clicks on the arrow) and cropped

`rich-text-scrolled.dir`: cropped rich text with a scroll position, a negative one, and none with the height 0

`rich-text-inks.dir`: rich text with all inks over another one and the stage, the last four rows with a blend of 50

`rich-text-blends.dir`: rich text with the ink blend and all blends from 0 to 100 in steps of 5

`picture-members.dir`: members with QuickDraw pictures, with all inks, colors and sizes

`picture-with-bitmaps.dir`: a picture member with bitmaps and shapes, Director for Windows shows only the bitmaps since 7

`do-variables.dir`: which variables `do` and `value` read and change

`oval-sizes.dir`: ovals and round rectangles of different sizes, filled and as outlines

`shape-borders.dir`: filled ovals, round and plain rectangles with borders and patterns

`shape-castNum.dir`: castNum, pattern, type and stretch of shapes without a member

`puppet-types.dir`: the type of puppets in empty channels, set before and after castNum

`picture-with-field.dir`: A new picture of a member shows at once, together with a field changed before

`duplicate-with-field.dir`: Whether duplicate shows the new member at once

`import-with-field.dir`: Whether importFileInto shows the new picture at once

`media-with-field.dir`: Whether a new media of a member shows at once

`member-command-values.dir`: What duplicate, move, erase and copyToClipBoard return

`play-return.dir`: The frame `play done` returns to, for `play` in `enterFrame`, `idle` and `exitFrame`

`button-inks.dir`: Buttons and fields with all inks on a colored stage

`transition-types.dir`: plays the 52 types of score transitions, one after the other

`menu-bar-overflow.dir`: a menu bar with more titles than fit

`menu-long-title.dir`: a menu with a title which is wider than the screen

`menu-long-items.dir`: menus with long words, and with 60 rows

`window-palette.dir`: windows of type 49 with a short and a long title, active and not

`palette-order.dir`: the order of two palettes (windows of type 49) and an ordinary window

`field-focus-early.dir`: which field is edited after "the editableText" and "the visible" of a sprite, hilite and a change of the member

`field-start.dir`: a field which startMovie makes editable, and its selection afterwards

`value-chars.dir`: value() of texts with characters which mean nothing in Lingo, and of unfinished expressions

`sprite-number.dir`: fractions, void and 0 as the number of a sprite

`step-transition.dir`: stepFrame of an object in the actorList in a frame with a transition

`go-in-stepframe-again.dir`: an object in the actorList which uses "go" in several stepFrames

`field-order.dir`: an editable field with sprites above it, letters are typed

`video-sprites.dir`: one digital video in two sprites, each with its own time and rate (needs `clock.mov`)

`video-depths.dir`: uncompressed films with 1, 2, 4, 8, 16, 24 and 32 bits (needs `depth*.mov`)

`video-wait.dir`: the tempo channel waits for the end of a video: a plain one, with control bar (playing, not started), looping, with `stopTime`, backwards, paused at the start, stopped (needs `clock.mov`)

`jump-in-idle.dir`: a script of the stage goes to a frame and to a movie while a window gets idle events

`film-loop-clicks.dir`: mouse events of sprites in film loops, with `the clickOn` and `the rollover`

`key-after-jump.dir`: keys typed into a field whose key script goes to another frame

`film-loop-steps.dir`: when film loops step on, slow frames, `updateStage` and jumps

`text-border-inks.dir`: fields with border, gutter and shadow in 16 inks

`text-gutter-inks.dir`: fields with two of border, gutter and shadow in 16 inks

`text-ink-colors.dir`: fields with colours of the sprite in several inks

`text-border-ink-colors.dir`: fields with a border and colours of the sprite in several inks

`score-sound-stop.dir`: a sound of the score after `sound stop`

`score-sound-puppet.dir`: a sound of the score after `puppetSound`

`sound-after-jump.dir`: `sound playFile` over `go to movie` and back

`short-loops.dir`: which sounds with loops of 1, 2 and 3 frames still play after 1.5 seconds

`film-loop-updates.dir`: `updateStage` in a long handler: film loops stand still in Director 4 and go on in 5

`wait-idle.dir`: `idle`, frame and mouse events while the tempo channel or `delay` waits, and `go` during that; it writes the half seconds and the number of `idle` (0, 1 or n) before each event

`video-inks.dir`: a stopped film with all inks and blends, seven in each row: direct to stage (1), not direct (2 to 4), since 7 also as a member of the QuickTime Xtra, not direct (5) and direct (6)

`idle-time.dir`: `idle` always goes to frame 3, with 60 or 15 frames a second and a slow stepMovie: held there or not

`value-symbols.dir`: value() of numbers behind `#`, which stay numbers: `#5` is 5, `[#5, #6]` is `[5, 6]`

`field-focus-blocked.dir`: sprites which keep the fields behind them from being edited: a bitmap with the editable flag, hidden and empty sprites

`point-values.dir`: what points and rects keep: fractions, VOID, texts and lists

`field-hilite.dir`: `hilite` of parts of fields which are not edited: again, behind the end, with new text, font, place and color, in two sprites

`field-hilite-redraw.dir`: which changes take away the `hilite` of a field which is not edited: another sprite over it, the same place, text, font or color again, ink, member, visible

`key-characters.dir`: `the key` and `the keyCode` of Home, End, Insert, Page Up, Page Down, F1, F5, Enter of the keypad, Delete, left and a letter

`new-field-width.dir`: the size of fields and buttons made by `put into` and `new()`, before and after they get a text

`update-prepare.dir`: which handlers `updateStage` calls in startMovie, stepFrame, prepareFrame, enterFrame, exitFrame and endSprite

`frame-hook.dir`: when the perFrameHook is called, with the actorList, `updateStage` and a transition

`release-waits.dir`: who gets mouseUp when the script of mouseDown waits for the release, or changes what lies under the mouse

`release-new-member.dir`: whose cast script gets mouseUp when the pressed sprite has got another member, with and without a script which waits

`pass-casts.dir`: `pass` of a handler in a movie script goes on to the movie scripts of the next cast
