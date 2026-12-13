# mklotzpy

## This repository

This repository contains software utilities for common machine shop calculations, written by Marv Klotz, and some attempts to convert them into a format which is easier to run.

They were taken from Marv's website, which was formerly at http://myvirtualnetwork.com/mklotz/, but this seems to have gone offline in 2024. It's archived by the Wayback Machine at <https://web.archive.org/web/20240116135236/https://www.myvirtualnetwork.com/mklotz/>.

The utilities were made available for free. Marv also gave personal permission to make them available on GitHub in 2021 when I created this repo:

> "I'll tell you the same thing I've told all the people who have made a similar request - you have my full permission to recode the material into whatever language you like and distribute the result however you wish."
>
> - Marv Klotz

## Project status

As of December 2026, this project is going on hiatus. Not much progress has been made, and other (better) projects have been set up in the mean time - see section "Other, better projects" below.

You can still submit issues etc here, but there's probably not going to be anything new on this project.

## Why does this repository exist?

This repository was made for these reasons.

1. **In case Marv's website becomes unavailable.** These are great utilities, and it would be a shame ~~if they were lost for whatever reason~~. Updated 2026: they have now become unavailable (except through the Wayback Machine), so this is now more true than ever.
1. **To make them easier to download and view.** They were available on Marv's website as a series of zip archives, which couldn't be viewed online without downloading them. This GitHub repository allows you to browse the contents online, and download them all at once.

The original intent was to convert all of the utilities to Python. These utilities were written in C for DOS, and the available binaries are compiled for DOS. It is possible to run them with an emulator, like [DOSBox](https://www.dosbox.com/), but Python scripts are much easier to run on modern devices. The attempt to convert to Python here has paused, but there are other efforts to convert Marv's work, see below.

## Other, better projects

As stated in "Project status" above, this repo will likely never finish its mission to make Marv's utilities available in a format which can be used on modern operating systems.

The following projects do this, but better. (*AI disclosure: from the descriptions of these projects, it sounds like they all used some kind of machine-learning tool to accelerate development, so take that into consideration if that's something you care about.*)

### mkutils, by Rod Brown

There is a website, <https://www.mkutils.com/>, which provides online versions of all of Marv's utilities.

The site doesn't have explicit author information on it, but links to <https://buymeacoffee.com/mkutils>, which has a bio that states the author is Rod Brown.

Rod also posted a link to the site on a web forum (<https://www.homemadetools.net/forum/complete-klotz-utilities-web-110625>), and got a response from Marv himself in February 2026, thanking Rod for his work.

### mklotz-calculators, by mendip-defender

There is a complete set of conversions of the utilities to Python, <https://github.com/mendip-defender/mklotz-calculators>, which is published by Github user mendip-defender.

That project has essentially the same goal as this repository, but has succeeded in converting all of the utilities.

mendip-defender originally submitted their work to me as a fork of this repository. I thanked them for the offer, but since their work didn't extend the stub here, but rather was its own whole separate project, I recommended they just make it a separate repo. I recommended they copy the `archived_utilities/` directory from here, because firstly it's not my work (it's Marv's), and secondly to help preserve the original utilities as far as possible; they agreed, so you can find them there.

That project took the same strategy as this repo, converting utilities one-to-one from C to Python. They also added a graphical wrapper, which allows the utilities to be run in a more intuitive way.

### mwkGo, by David Banham

There is a complete set of conversions of the utilities, <https://github.com/dsbitor/MWKCalculators/>, which is written in Go-lang. Their username on Github is dsbitor, but they also link to the repo on a forum post (<https://www.model-engineer.co.uk/forums/topic/marv-klotz-calculators-for-model-engineers/>) where they identify themselves as David Banham.

I haven't tried running their code, but it seems to be a comprehensive translation of all of Marv's utilities, and I think that's worthy enough to include it here.

## How do I run the utilities?

### DOS EXE

To run the original DOS versions (.EXE files), get a DOS emulator like [DOSBox](https://www.dosbox.com/).

For Debian-based Linux distributions, DOSBox is available through APT.

```bash
sudo apt-get install dosbox
```

Then, simply run the script. During testing, this was a matter of going to the directory containing one of the executables in a terminal, and running it as so (in this case, the 3WIRE utility):

```bash
dosbox 3WIRE.EXE
```

This will bring up a DOS shell running the script. Many of the utilities, like 3WIRE mentioned above, have prompts with default values, listed in square brackets, which are used if you press enter without giving a value.

Many of the utilities also have a help file (with the extension .TXT), with some instructions from Marv on how to use them.

### Python

Only three have been converted at time of writing, with no plans to do any more. This repository mostly functions to archive Marv's original work.

For each utility for which three is a Python conversion, simply run the .py file using the Python interpreter. For example:

```
python3 3wire.py
```

The aim was to reproduce the functionality of Marv's originals as closely as possible, including default values.

## What about licensing?

The maintainers of this project are not the copyright holder of the C source files available in this repository. As far as we know, all of the C versions of the utilities here were written by Marv (his website does have 'submitted software' that were written by other people, but they are not reproduced here). 

From a legal standpoint, the only thing like licensing on Marv's website is his declaration that they are 'freeware'. This doesn't have a firm legal definition, but it's clear that he wants this software to be distributed as freely as possible.

Any files here that were written for this project are released under the permissive MIT license (as per the LICENSE file). Beyond that, you may use them for whatever purpose you'd like, with no need to seek our permission or give anything in return.

## Troubleshooting

If you're having problems with anything provided here, you're welcome to open an issue here on GitHub.

However, if you're having technical issues with a particular utility, or want help with an engineering or machining problem, we're unlikely to be of much help. You can of course open an issue here, and we'll help you as much as I can, but ~~you'll probably have better luck asking Marv yourself~~. As of 2026, Marv's website is unavailable, and we don't know how to contact him. Your best bet is probably to find a machinist forum and ask for help there.

## Contributing

As of 2026, this repository is dormant. There are other, better projects which convert Marv's utilities (see "Other, better projects" above), so this project will probably never be completed.

If you'd like to contribute to this project, or take it over entirely, you're welcome to submit a pull request or raise an issue. If I don't respond in a timely fashion, you have my permission to just fork it and continue development without me.

If you've made your own translation of Marv's utilities, feel free to contact me and I'll likely add you to the recommended projects listed here.

## Contributors

* [Andy Goulden](https://github.com/andygoulden) - creator and maintainer
* [Bradley Slavik](https://github.com/BradleySlavik) - `mandrel.py`
