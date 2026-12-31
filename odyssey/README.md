# The Long Way Home: a small-business Odyssey

An animated film of about 16 minutes. Odysseus runs a small company, wins his war, and cannot get home for dinner.
Each stop on the way is a chapter of the e-book *From Gut Feel to Good Decisions*.

| Chapter in the film | What it shows | Source |
|---|---|---|
| The Lotus Eaters | "It's always been three": a habit is a decision nobody makes any more | e-book ch. 1, 14 |
| The Bag of Winds | 20% off everything: conversion up 26%, money down | ch. 11 |
| The Goddess on the Beach | goal, data, change, check, repeat; the €95,000 café roster | ch. 5, 7, 14 |
| The Cyclops | one eye, one number: revenue; the best seller that loses €60,927 | ch. 6, 10 |
| Circe's Spreadsheet | people used as cables; AI writes the program; a house for the data | ch. 18-20 |
| The Land of the Dead | customers who go quiet, in order of the money at risk | ch. 8, 9 |
| The Sirens | AI without definitions; a person decides | ch. 20 |
| Scylla and Charybdis | too little stock, too much stock; €46,000 released | ch. 12 |
| Poseidon | one cash plan, sailed a thousand times | ch. 15 |
| The Bow and the Twelve Axes | who owes the money; twelve numbers on one page | ch. 15, 17 |

The figures come from the published demonstrations, which use synthetic data. The credits of the film say so; please keep that card.

The video file itself (`The-Long-Way-Home.mp4`) is not in the repository; `.gitignore` leaves it out because of its size.

## Changing the film

The words are in `source/screenplay.py`, the pictures in `source/scenes1.py` to `scenes3.py`, the score in `source/music.py`.
It needs Windows (for the voices), Python with `numpy`, `scipy`, `PyQt5` and `imageio-ffmpeg`. From this folder:

    python source/voices.py                     # voices and timing
    python source/music.py --scene lotus        # sound of one scene; repeat for each of the twelve
    python source/music.py --mix                # everything heard, in one track
    python source/film.py --scene lotus         # pictures of one scene; repeat for each of the twelve
    python source/film.py --join The-Long-Way-Home.mp4

The scenes are, in order: prologue, lotus, winds, athena, cyclops, circe, under, sirens, strait, storm, ithaca, home.
Working files go to the folder named in the environment variable `ODYSSEY_BUILD`, or to the temp folder.
`python source/film.py --sheet some-folder lotus` draws one still per line of the script, which is the quick way to check a change.
