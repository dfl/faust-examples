


# Tanpura

A plucked string with a jawari (the curved bridge that makes a tanpura buzz), for [Faust](https://faust.grame.fr),
and a four-string tanpura made of it.

    faust2caqt tanpura.dsp      # or paste both files into the Faust IDE

https://github.com/user-attachments/assets/dbe8a93b-2c41-475e-a8a8-1d0adf854095

*The player starts muted: click the speaker icon to hear it.* Also as an [mp3](tanpura.mp3).

In the Faust IDE or the built app, press *Play* to start. *Jawari* at 0 is a plain string. For more, edit the arguments of `tp.tanpura` in `tanpura.dsp`: beating, decay, the place of the thread, the body and its width, and how uneven the player's timing is.

| Function | |
|---|---|
| `jawariString` | the string: waveguide, jawari, stiffness, loss, pluck |
| `bridge` | a few resonances of the top, through which the strings pass energy to each other |
| `body` | 60 invented resonances in place of a gourd, spread from left to right |
| `cycle` | plucks N strings in turn |
| `tanpura` | all of it, in stereo |

## How it works

Near its end the string lies on the bridge, over a cotton thread. While the string presses down, the wave turns round
at the thread; while it lifts off, the wave runs on to the end and comes back a little later. The two halves of each
swing travel different lengths, so the wave shears a little in every period, and the high partials grow over the
first seconds after the stroke. That does not depend on how hard the string is plucked. The pluck itself is soft and
gives almost only the fundamental. Lengths are fractions of the string, and decay times are in seconds.

It was tuned at 48 kHz. At 44.1 and 96 kHz the balance of the bands is within about 1.5 dB of that.

The numbers were set by hand, by ear and from spectrograms. Neither the string nor the body is a measured instrument.

## Test

    make -j4 check  # needs faust, a C++ compiler, Python with numpy

References are in `tanpura.lib`.

## License

[AGPL-3.0-or-later](../LICENSE). Versions published before 2026-12-27 were under the MIT license.
