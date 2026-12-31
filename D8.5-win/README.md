Tests for Director 8.5
=======================

`frame-events.dir`: order in which sprites, cast members, the frame and the movie get `enterFrame` and `exitFrame`

`timeouts.dir`: when timeout objects call their handler, and which events their targets get

`flush-input.dir`: keys and clicks during a long handler, with and without flushInputEvents()

`transition-xtras.dir`: members and transitions of the Xtras DmFade, DmPack1, DmPack2, DmXtremePack, DMStars and DMWaves. Director needs these Xtras for it, ScummVM does not

`picture-with-bitmaps.dir`: a picture member with bitmaps and shapes, Director for Windows shows only the bitmaps since 7

`do-variables.dir`: which variables `do` and `value` read and change

`japanese-equal.dir`: which characters are equal: full-width and ASCII, forms of kana. In Director 4 also the order.

`japanese-chars.dir`: characters of two bytes are one character in `char`, `length`, `offset`, `contains`, `put`, `delete`.

`japanese-breaks.dir`: which of two characters may stand on both sides of a line break (kinsoku), as 0 and 1 for each pair: letters, kana, brackets, punctuation, half-width.

`japanese-lingo.dir`: full-width letters, digits and operators in scripts, Japanese names of variables and symbols.

`japanese-names.dir`: which members are found by a name with other forms of its letters and kana, and which one of two such members. Every search has its own name, since Director remembers the results.

`japanese-date.dir`: the form of `the date` and `the time`, without values which change.

`new-field-align.dir`: the alignment of a field made with `new(#field)`: center before 7, then left.

`old-score-scripts.dir`: Score scripts of a Director 5 movie, which has no behaviors yet, get the mouse events

`old-score-outdated-lingo.dir`: The same in a movie with the flag for outdated Lingo

`transition-types-windows.dir`: plays the 52 types of score transitions, one after the other

`flash-typing.dir`: typing into the texts of a Flash movie: letters, editing keys, selections, tab, `Selection` and its events

`flash-tab.dir`: clicks and tabs between two fields and the texts of a Flash movie

`flash-clicks.dir`: clicks on a Flash sprite without a script and on a sprite below it

`flash-jumps.dir`: `go` in the events and links of a Flash movie, in lock step and with its own frame rate

`field-hilite-sprites.dir`: in which sprites the `hilite` of a field is seen: with and without a sprite, another field, a bitmap or nothing in between, two sprites, hidden sprites

`field-selection-property.dir`: `the selection of member` of fields together with `the selStart`, `the selEnd` and `hilite`, for edited and other fields

`text-end.dir`: a text member with the end mark of its document and other data behind it, as Director 8 sometimes writes them
