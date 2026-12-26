


# Tanpura

A plucked string with a jawari (the curved bridge that makes a tanpura buzz), for [Faust](https://faust.grame.fr),
and a four-string tanpura made of it.

    faust2caqt tanpura.dsp      # or paste both files into the Faust IDE

https://github.com/user-attachments/assets/91fba629-6184-451b-ae98-aa392a15b90c

*The player starts muted: click the speaker icon to hear it.* Also as an [mp3](tanpura.mp3).

In the Faust IDE or the built app, press *Play* to start. *Jawari* at 0 is a plain string. For more, edit the arguments of `tp.tanpura` in `tanpura.dsp`: beating, decay, the curve of the bridge, the body and its width, and how uneven the player's timing is.

| Function | |
|---|---|
| `jawariString` | the string: waveguide, contact, stiffness, loss, pluck |
| `contact`, `jawariProfile` | the parts of the bridge, to use in your own strings |
| `body` | 60 invented resonances in place of a gourd, spread from left to right |
| `cycle` | plucks N strings in turn |
| `tanpura` | all of it, in stereo |

## How it works

The points of the string nearest the bridge are separate waveguide junctions above a parabola. A point that would go
below the surface is put back on it, and half of the correction leaves in each direction. So the bridge keeps feeding
the high partials while the string rings, and the bright region slides down as it fades. The top of the parabola is
where the cotton thread sits. Lengths are fractions of the string, and decay times are in seconds.

It was tuned at 48 kHz. At 44.1 kHz the balance of the bands is within 1 dB of that. At 96 kHz the bridge has twice as
many points, and the bands above 2.4 kHz differ by up to about 7 dB.

The numbers were set by hand, by ear and from spectrograms. Neither the string nor the body is a measured instrument.

## Test

    make -j4 check  # needs faust, a C++ compiler, Python with numpy

References are in `tanpura.lib`.
