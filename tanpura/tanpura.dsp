declare name "Tanpura";
declare description "Four-string tanpura drone with a jawari bridge";
declare copyright "(c) 2026 David Löwenfels";
declare license "AGPL-3.0-or-later";

import("stdfaust.lib");
tp = library("tanpura.lib");

play   = checkbox("[0]Play");
sa     = hslider("[1]Sa [tooltip:MIDI note of the middle strings]", 48, 43, 60, 1) : ba.midikey2hz;
first  = ba.selectn(3, nentry("[2]First string [style:menu{'Pa':0;'Ma':1;'Ni':2}]", 0, 0, 2, 1), 3/4, 2/3, 15/16);
tempo  = hslider("[3]Tempo [unit:bpm]", 55, 20, 120, 1);
jawari = hslider("[4]Jawari", 1, 0, 1, 0.01) : si.smoo;
couple = hslider("[5]Bridge [tooltip:How much the bridge gives way: the strings lose energy to the body and to each other]", 0, 0, 1, 0.01) * 0.001 : si.smoo;
volume = hslider("[6]Volume [unit:dB]", -6, -40, 6, 0.1) : ba.db2linear : si.smoo;

// More to change in the library: beating, decay, thread, body, width, looseness
process = tp.tanpura(sa, first, 2, 20, jawari, 0.00175, 1, 0.35, couple, tempo, 0.04, play) : par(i, 2, *(volume));
