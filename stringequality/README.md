# String equalitytables

Different version of director have different ideas of what characters are equal.
These tables are created in their respective Director versions and platforms.
The original files and tools to generate the tables are stored in this directory 
to make the generation reproducable.

## Director side of things

For the windows versions, the tables are generated as a global variable called table.
In the Message window the tables are printed with `put table` and copy-pasted into a text file. 
For the mac versions the output is different and also copy-pasted into a text file.
For D3 mac and D4 mac the tables are the same.

For Director 8, the handlers in EQD5W.DIR do not survive the movie
conversion, so the table was generated from the Message window instead:
declare `global table`, then load `gentable-win-messagewindow.ls` with
FileIO and run it with `do`. It writes the table straight to a text file:

    global table
    fileObj = new(xtra "fileio")
    openFile(fileObj, "C:\gentable-win-messagewindow.ls", 1)
    s = readFile(fileObj)
    closeFile(fileObj)
    do s

D8-win-equalitytable.txt was generated this way in Director 8.0 (English)
and is byte-identical to the D6 and D7 tables.

D11-win-equalitytable.txt was generated in Director 11.5, 11.0 and 12.0 give the same.
Strings are Unicode there, so the table has the characters 0 to 383. Director 9.0
and 10.1 still give the table of D8.

## ScummVM side of things

The tables can be read and outputted with the corresponding python files.
For `createtable-win.py` append the filename of the table.

These string equality tables are used in `engines/director/util.cpp`.
