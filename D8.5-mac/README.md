Tests for Director 8.5 for Macintosh
=====================================

`frame-events.dir`: order in which sprites, cast members, the frame and the movie get `enterFrame` and `exitFrame`

`begin-end-sprite.dir`: order in which the frame script and the sprites get `new`, `beginSprite` and `endSprite`

`abort-send-sprite.dir`: which scripts `abort` ends when it is used in a handler called by `sendSprite` or `sendAllSprites`

`send-sprite-fallback.dir`: which scripts get a message of `sendSprite` or `sendAllSprites` that the sprite does not handle

`put-after-member.dir`: whether `put ... after` and `put ... before` a variable with a cast member change the variable or the member

`text-chunks.dir`: chunks with dot syntax, such as `v.word[2]`, of strings, fields and text cast members

`list-index.dir`: `getAt` and `setAt` of property lists with a property instead of a number

`put-variable.dir`: `put` and `delete` with local variables and arguments, and their chunks

`list-count.dir`: the `count` property of lists and property lists

`nested-lists.dir`: lists which are properties of lists and of script instances, with indexes and `count`

`sprite-member-color.dir`: the colors and the type of a sprite in an empty channel once Lingo gives it a member

`unpuppeted-sprite.dir`: when a sprite made by Lingo without `puppetSprite` is gone again

`picture-border.dir`: a bitmap loses the white border of a picture set by Lingo

`loose-scripts.dir`: when score scripts run whose statements are not in a handler

`loose-scripts-old.dir`: the same as loose-scripts.dir with Allow Outdated Lingo

`image-of-member.dir`: `new(#bitmap)`, setting and changing the image of a member

`copy-pixels.dir`: `copyPixels()` between images: inks, blend, colors, mask, quads, depths

`large-script.dir`: arguments and local variables of handlers after more than 64 KB of code in one script

`image-shapes.dir`: `draw()`, `fill()` with shapes and borders, flood filling and `crop()` of images

`stage-image.dir`: `(the stage).image`: reading, drawing into it, and what sprites and updates do to it

`image-masks.dir`: `createMask()`, `createMatte()` and `trimWhiteSpace()` of images

`duplicate-member.dir`: `duplicate()` of cast members as a function, method and command

`stage-picture.dir`: `the picture of the stage`, and which depth and palette a member gets with a picture

`do-case.dir`: `case` statements and fields in strings for `do`

`do-dots.dir`: dot syntax and assignments without `set` in strings for `do`

`list-order.dir`: order of lists and mixed types in comparisons, sorting, `max` and `min`

`duplicate-empty.dir`: `duplicate` with an empty place of the cast as the source

`handler-scope.dir`: a frame script and a movie script with a handler of the same name

`point-fractions.dir`: points and rects with fractions, `offset`, `inflate` and `map`

`field-box.dir`: text styles, box properties and `hilite` of fields and of parts of their text

`moveable-loc.dir`: positions of a moveable sprite which the score or Lingo also moves

`scroll-field.dir`: `scrollTop`, `scrollByLine` and `scrollByPage` of fields

`shape-patterns.dir`: where patterns and tiles of shapes start, and the pixels of ovals

`shape-blend.dir`: shapes with a blend and different inks, with and without the ink limitations of D6

`number-formats.dir`: floats as text with several values of `the floatPrecision`, `exp`, `integer` and `findPosNear`

`text-order.dir`: order and equality of strings with case and accents, and both tables of all characters

`field-positions.dir`: `charPosToLoc`, `locToCharPos`, `linePosToLocV` and `locVToLinePos` of a field with several alignments, margins and styles

`score-recording.dir`: `beginRecording`, `updateFrame`, `insertFrame`, `deleteFrame`, `clearFrame` and `endRecording`, `go` behind the end

`key-pressed.dir`: `keyPressed` with key codes and characters, press keys while it plays (8 seconds)

`word-order.dir`: order of words with hyphens, apostrophes and upper case letters

`sprite-rect.dir`: when `the rect`, `left`, `width` and `loc` of a sprite, `intersects` and `within` see a new place

`sprite-rect-events.dir`: `the left` and `the locH` of a sprite in the events of a new frame

`sprite-hit.dir`: whether `rollOver`, `constrainH`, `constrainV` and `the constraint` use the set or the drawn place of a sprite

`text-inks.dir`: background and letters of fields and buttons with all inks on a colored stage

`stage-leftovers.dir`: what wipes pictures left on the stage by trails (transitions, `erase member`)

`sprite-sizes.dir`: place of stretched bitmaps with a registration point, drawn and set size of fields and buttons

`bitmap-blend.dir`: 1-bit and 8-bit pictures with a blend and all inks, not stretched and stretched, with and without the ink limitations of D6

`bitmap-colors.dir`: foreColor and backColor of 1-bit and 8-bit pictures with all inks, without and with a blend

`stretch-flag.dir`: Setting the size of a sprite switches the stretch of sprite on

`field-redraw.dir`: What a script changes in a field shows at once, moved sprites wait for updateStage

`deep-masks.dir`: Ink mask with masks of 1 to 32 bits

`stretch-back.dir`: The set size of a sprite comes back when its stretch is switched on again

`click-place.dir`: A sprite moved by a script is clicked at its old place until the stage is updated

`idle-move.dir`: Writing to a field does not draw the other sprites which were moved before

`tempo.dir`: puppetTempo against the tempo channel: next frames, loops, jumps, delays and special values

`tempo-long.dir`: Which tempos count when a jump skips them, in a score of 130 frames

`palette-inks.dir`: Arithmetic inks at 8 bits with the palette Pastels, over changing backgrounds

`tint-inks.dir`: Inks lighten and darken for bitmaps, a field and a shape: plain, blended and stretched

`turned.dir`: rotated, skewed and flipped bitmaps and the `quad` of sprites with four inks, then the values after setting each property

`turned-clicks.dir`: Which places of rotated, skewed, perspective and folded bitmaps take a click

`turned-loop.dir`: A film loop of rotated and skewed bitmaps, stretched and rotated itself

`stretched-loop.dir`: A film loop of stretched bitmaps, in its own size and stretched

`start-movie.dir`: order of the events when a movie starts, and that startMovie runs with the first frame on the stage

`start-movie-jump.dir`: the same with `go to frame 3` in startMovie

`start-movie-again.dir`: goes to itself with `go to movie` and starts anew then

`window-file-again.dir`: sets `the fileName of window` to the movie which the window has already

`loc-z.dir`: which sprite the locZ draws in front, when it takes effect and when it is reset

`alert-hook.dir`: what the alertHook gets for errors and alerts, and what happens after each of its answers

`immediate-behaviors.dir`: a click on an immediate sprite with two behaviors sends mouseDown and mouseUp to both at once

`script-instances.dir`: the scriptInstanceList of sprites read, changed, shared and set by Lingo

`behavior-pass.dir`: pass and stopEvent in several behaviors of a sprite, for exitFrame and sendSprite

`click-scripts.dir`: which sprites catch clicks and rollovers, by the handlers of their behaviors and cast scripts

`new-shape.dir`: members made by `new()` without media, lineSize and rect of a shape

`go-in-message.dir`: a handler called with sendSprite or call goes to another frame, the calling loop goes on

`puppet-spans.dir`: sprites changed by Lingo, with and without `puppetSprite`, when a sprite of the score begins or ends in their channel

`member-size.dir`: size of sprites whose member is replaced by Lingo, with and without the stretch

`cue-points.dir`: cue points of a sound: the arguments of cuePassed, isPastCuePoint with numbers and names, and the waits in the tempo channel, for sounds of the score and of Lingo

`char-numbers.dir`: `numToChar` with numbers outside of 0 to 255, and which characters `symbol` keeps

`new-types.dir`: a member of each type made by `new()`, its type and some defaults, limits of transitions, and the numbers for errors

`font-map.dir`: which font, size and letters fields get from the cross-platform font map: several lines for a font, missing fonts, `Map None`, size maps, comments and wrong lines, and names set by Lingo

`save-movie.dir`: changes and makes members and records frames, saves itself as `saved.dir` with `saveMovie`, goes there and writes what it finds; the field "log" of `log.dir` has the same text except the list of the members. With `gPart = 3` in the Message window it does nothing. Without the recording in D6, because Director 6.0 crashes when `startMovie` records

`window-boxes.dir`: a scrolling field and two windows in the look of Mac OS 9, to be used with the mouse: boxes of the title bar, size box, moving, and the first click on the Stage, which does not scroll

`alert-box.dir`: two alerts, one with a short text and one with four lines, in the look of Mac OS 9; the button is pressed, left and pressed again

`preferences.dir`: stores texts with `setPref` and reads them with `getPref`, names with and without extension, empty and missing texts

`call-ancestor.dir`: `callAncestor` and `call` with objects that have ancestors, with lists and with arguments; `missing 1` to `missing 7` in the Message window show the script errors

`script-objects.dir`: scripts and their instances used with the list functions and with brackets, `new` of an instance, their text form, `deleteAll` and (8.0 and later) `rawNew`

`sprite-behaviors.dir`: sprites used as their behaviors, comparing lists, naming the current frame, and the list of sound devices

`script-equality.dir`: comparing scripts of the same name, their instances and decimal numbers which are nearly equal

`call-objects.dir`: messages which `call` sends to lists and points (7.0 and later), and the results of the commands which change lists

`duplicate-script.dir`: copies of script members and of a member with a script work on their own, and which of two movie scripts with the same handler answers

`bitmap-tints.dir`: foreColor and backColor with values between 0 and 255 in every channel, which shows that colors are combined bit by bit

`sound-loops.dir`: which looped sounds with missing or wrong loop points still play after 1.5 seconds, as text on the stage

`blend-values.dir`: the values which `the blend of sprite` tells after each one from 0 to 100, 150 and -5 was set, as text on the stage

`key-in-loop.dir`: how `the key`, `the keyCode` and `the shiftDown` change in a repeat loop while keys are typed

`key-pressed-in-loop.dir`: the same as key-in-loop, with `the keyPressed` read in the loop

`go-next.dir`: when `go next`, `go previous`, `go loop`, `go the frame` and `go to frame` change the frame, seen from the script which jumps

`current-sprite.dir`: `the currentSpriteNum` in handlers called with sendSprite, call and directly, also when they change the frame

`own-commands.dir`: handlers with the names of commands for members (erase, duplicate, move…), called with members and with other values

`text-files.dir`: importing text and HTML files with importFileInto and the fileName of a member

`continued-lines.dir`: which characters continue a line in do and value()

`method-go.dir`: handlers of a behavior called as methods of its sprite, also when they change the frame

`timeout-sprite.dir`: timeouts with a sprite as target call the handlers of its behaviors, then those of the movie

`random-seed.dir`: numbers of random() after setting the seed, and random() with a range

`enter-begin.dir`: mouseEnter waits until all behaviors have got beginSprite

`field-in-bitmap.dir`: Lingo puts an editable field into a sprite which has a bitmap in the score

`last-chunk.dir`: deletes the last char, word, item and line of a text, and asks for the result of a function and of a command

`release-outside.dir`: who gets mouseUp and mouseUpOutside if the button is released on another sprite, or none

`menu-names.dir`: counts custom menus and their items and finds them by name (also with accents), the text of the menu is written by Lingo

`begin-place.dir`: places and sizes of sprites which are read right after they are set, in beginSprite, prepareFrame, enterFrame and exitFrame

`close-handler.dir`: opens, closes and hides a window; which events its movie gets, and what a "go" in closeWindow does

`window-click.dir`: mouse positions of clicks in a window with a title bar, before and after its rect is set

`missing-cast.dir`: a cast library whose file is missing: count, name, number, fileName, members

`bitmap-palette-casts.dir`: bitmaps which use the palettes of other casts, in internal and external casts

`palette-cast-order.dir`: two bitmaps with palettes of other casts, which their cast lists in another order than the movie

`palette-cast-skipped.dir`: a bitmap with the palette of cast 3, the only one in the list of its cast

`picture-members.dir`: members with QuickDraw pictures, with all inks, colors and sizes

`picture-with-bitmaps.dir`: a picture member with bitmaps and shapes, Director for Windows shows only the bitmaps since 7

`do-variables.dir`: which variables `do` and `value` read and change

`null-values.dir`: `<Null>` as the result of messages without a handler, and as `me` without an object

`removed-lingo.dir`: words which Director 7 does not know any more, and what an unknown one does

`loop-spans.dir`: which sprites end and begin when the movie plays on from its last frame to frame 1

`window-events.dir`: the events of a window which Lingo opens, moves, resizes, hides, changes and closes

`shape-castNum.dir`: castNum, pattern, type and stretch of shapes without a member

`puppet-types.dir`: the type of puppets in empty channels, set before and after castNum

`sprite-calls.dir`: calling handlers of the behaviors with their sprite as the first argument

`sprite-props.dir`: properties of the behaviors as `the PROPERTY of sprite`

`window-film-loop.dir`: a film loop in a window shows the members of its own movie, not the ones of the stage (needs `stretched-loop.dir`)

`import-dither.dir`: importFileInto with and without `#dither` on a stage with 256 colors (needs `colors.bmp` and `palette.gif`)

`bitmap-dither.dir`: the property dither of members and members with another palette on a stage with 256 colors

`bitmap-linked.dir`: linked pictures with and without dither on a stage with 256 colors

`linked-picture.dir`: size and regPoint of a bitmap member after a new fileName (za.pict, zb.pict, zc.pict)

`linked-import.dir`: importFileInto with #linked, with and without #dither, on a stage with 256 colors

`picture-with-field.dir`: A new picture of a member shows at once, together with a field changed before

`duplicate-with-field.dir`: Whether duplicate shows the new member at once

`import-with-field.dir`: Whether importFileInto shows the new picture at once

`media-with-field.dir`: Whether a new media of a member shows at once

`member-command-values.dir`: What duplicate, move, erase and copyToClipBoard return

`change-in-event.dir`: Which changes a script shows before its handler ends

`text-selection.dir`: Colors and width of the selection of text members

`text-fonts.dir`: Fonts of html and rtf, and what replaces missing ones

`scroll-bars.dir`: Scroll bars of fields and text members, clicked and dragged

`go-in-exitframe.dir`: What happens before `go` in `exitFrame` returns

`go-in-enterframe.dir`: What happens before `go` in `enterFrame` returns

`go-in-timeout.dir`: What happens before `go` in the `exitFrame` of a timeout object returns

`play-in-exitframe.dir`: What happens before the round of `exitFrame` goes on after `play`

`play-return.dir`: The frame `play done` returns to, for `play` in `enterFrame`, `idle` and `exitFrame`

`transition-types.dir`: plays the 52 types of score transitions, one after the other

`window-close.dir`: which of two windows, or the stage, gets active when the other one is closed, hidden, forgotten or moved to the back

`menu-bar-overflow.dir`: a menu bar with more titles than fit

`menu-long-title.dir`: a menu with a title which is wider than the screen

`menu-long-items.dir`: menus with long words, and with 60 rows

`window-types.dir`: the frames of all windowTypes, also without a title and without a visible title

`window-close-box.dir`: closing two windows with their close boxes, which one gets active

`message-go.dir`: messages to several behaviors, the first one changes the frame

`window-palette.dir`: windows of type 49 with a short and a long title, active and not

`window-narrow.dir`: the rect of windows which are too small for their title bar, for each windowType

`field-focus.dir`: which field is edited after "the editable" and "the visible" of a sprite, hilite and a change of the member

`field-focus-order.dir`: selection of an edited field when the member, the size or the text changes, with autoTab, hilite and several sprites

`field-focus-member.dir`: an edited field when "the editable" of its member changes too, alone and after the one of the sprite

`value-chars.dir`: value() of texts with characters which mean nothing in Lingo, and of unfinished expressions

`window-tiny.dir`: the size of windows which never got a rect and show the small movie tiny.dir, for each windowType

`sprite-number.dir`: fractions, void and 0 as the number of a sprite

`go-in-stepframe.dir`: "go" to another frame and back in the stepFrame of an object in the actorList

`go-in-prepare.dir`: "go" to another frame and back in the prepareFrame of the target of a timeout object

`step-transition.dir`: stepFrame of an object in the actorList in a frame with a transition

`field-order.dir`: an editable field with sprites above it, letters are typed

`video-sprites.dir`: one digital video in two sprites, each with its own time and rate (needs `clock.mov`)

`video-depths.dir`: uncompressed films with 1, 2, 4, 8, 16, 24 and 32 bits (needs `depth*.mov`)

`video-wait.dir`: the tempo channel waits for the end of a video: a plain one, with control bar (playing, not started), looping, with `stopTime`, backwards, paused at the start, stopped (needs `clock.mov`)

`unlisted-cast.dir`: a bitmap with a palette of an external cast which only its cast knows, not the movie (needs `palette.cst`, `picture.cst`)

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

`film-loop-behaviors.dir`: behaviors of sprites in film loops, also in a loop inside a loop: when they get `new`, `beginSprite` and `endSprite`, with `the spriteNum of me`

`film-loop-behavior-clicks.dir`: mouse events of behaviors in film loops, with `the clickOn`, `the rollOver`, `rollOver(N)`, `the mouseMember` and `the mouseChar`

`wait-idle.dir`: `idle`, frame and mouse events while the tempo channel or `delay` waits, and `go` during that; it writes the half seconds and the number of `idle` (0, 1 or n) before each event

`key-behaviors.dir`: keys which the behaviors of an editable field keep, pass on or stop, also with a jump; the field ends with "acjlm"

`save-reopen.dir`: saves itself as `second.dir`, goes there, changes the name of a member, saves again, goes back and there once more: step 4 must write "changed"

`video-inks.dir`: a stopped film with all inks and blends, seven in each row: direct to stage (1), not direct (2 to 4), since 7 also as a member of the QuickTime Xtra, not direct (5) and direct (6)

`video-below.dir`: pictures move over and under stopped films, the third one plays, the last one is not direct to stage: before 7 they leave holes

`idle-time.dir`: `idle` always goes to frame 3, with 60 or 15 frames a second and a slow stepMovie: held there or not

`value-symbols.dir`: value() of numbers behind `#`, which stay numbers: `#5` is 5, `[#5, #6]` is `[5, 6]`

`field-focus-blocked.dir`: sprites which keep the fields behind them from being edited: a bitmap with the editable flag, hidden and empty sprites

`point-values.dir`: what points and rects keep: fractions, VOID, texts and lists

`field-hilite.dir`: `hilite` of parts of fields which are not edited: again, behind the end, with new text, font, place and color, in two sprites

`field-hilite-redraw.dir`: which changes take away the `hilite` of a field which is not edited: another sprite over it, the same place, text, font or color again, ink, member, visible

`key-characters.dir`: `the key` and `the keyCode` of Home, End, Insert, Page Up, Page Down, F1, F5, Enter of the keypad, Delete, left and a letter

`update-prepare.dir`: which handlers `updateStage` calls in startMovie, stepFrame, prepareFrame, enterFrame, exitFrame and endSprite

`frame-hook.dir`: when the perFrameHook is called, with the actorList, `updateStage` and a transition

`missing-folder.dir`: getNthFileNameInFolder() with folders which do not exist, paths without a name and indexes below 1

`same-names/same-names.dir`: files of the same name in two folders and next to the movie, written, listed and deleted with FileIO

`field-hilite-text.dir`: what takes the `hilite` of a field away: `set the text of field`, `put into field`, another member or none in its sprite, a sprite which comes later; and where the text cursor is when the field is edited again

`release-waits.dir`: who gets mouseUp when the script of mouseDown waits for the release, or changes what lies under the mouse

`release-new-member.dir`: whose cast script gets mouseUp when the pressed sprite has got another member, with and without a script which waits

`real-names/real-names.dir`: scripts see the real name of a folder with a letter outside ASCII, in the path of the movie and of a cast, also after saving there

`pass-casts.dir`: `pass` of a handler in a movie script goes on to the movie scripts of the next cast
