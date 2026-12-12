# Collect results in a file

Gather the results of several calculations, or a console screen, in one text file.

Collect the results of several calculations in one text file, ready to print, email or paste into something you are writing.

* In this program, press *Add to PHOTO file* under any calculator's results. They are added to the end of the file along with the calculator's name and the time.
* On this page, you can see what has been collected, add text from the clipboard, and open or clear the file.
* At a Windows command prompt, run `python photo.py` after any command. Whatever text is on the screen is added to the file, just as Marv's `PHOTO.COM` did. Add a file name to use a different file.

## How it works

The original was a 16-bit assembly-language program that copied the DOS text screen to `C:\PHOTO`. Modern Windows can't run it, and does not let ordinary programs write there. This version reads the console window's contents through the Windows console functions and uses a file called `PHOTO.TXT` in your Documents folder.

## Running it

Choose it in the Windows program, or run `python photo.py`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

Frequently one of my (or somebody else's) programs writes a nice solution to a problem on the (text) screen.  You'd like to save this screen and incorporate it into something you're writing via your favorite editor or do some other problem with the program and assemble all the solutions into a single file for printing, transmitting, or incorporating.

These are cases where printing the text screen doesn't accomplish what you need.  I wrote PHOTO to deal with such situations.

Every time you type PHOTO at the DOS prompt, the program appends what is currently on the text screen to the file C:\PHOTO.  If C:\PHOTO doesn't exist, it will be created automatically.  If it does exist and already contains some screen copies, the current screen contents will be appended to whatever is already there.

So, for example, you can sit there knocking out mixtures (with MIXTURE - see MIXTURE.ZIP) and after each solution appears on the screen, type PHOTO (make sure PHOTO is in the path) and compile all these solutions into one file (C:\PHOTO).  When done, attach C:\PHOTO to the email you're sending to your friend who needs the data or print it for your own use.  After you've played with PHOTO for a while, you'll probably think of other creative ways to use it.  If you've downloaded L.COM (see L.ZIP), you can use it to view what is currently contained in C:\PHOTO or, more clumsily, type C:\PHOTO to the screen via MORE.

PHOTO is written in assembly language so I won't guarantee that it will work on everybody's system.  It doesn't do anything dangerous so, the worst damage it can cause if it doesn't work is to create a useless file in your root directory - no worse than running windows, which seems to consist mainly of self-created useless files.

PHOTO will NOT work with graphic screens.
