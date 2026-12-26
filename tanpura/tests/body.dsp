// A click through the body: what the two sides add up to against mono, then the two sides
tp = library("tanpura.lib");
click = 1 - (1 : mem) : mem;
process = click <: (tp.body(1, 0.35) <: (+, si.bus(2))), (tp.body(1, 0) : +) : route(4, 4, (1, 1), (4, 2), (2, 3), (3, 4));
si = library("signals.lib");
