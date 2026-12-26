// One string, one pluck, no body: what tests/check.py measures
import("stdfaust.lib");
tp = library("tanpura.lib");
process = tp.jawariString(32, hslider("freq",130.81,25,1000,0.01), hslider("t60",20,0.1,60,0.1), hslider("t60hi",5,0.1,60,0.1), hslider("stiff",0.3,0,0.9,0.01),
    hslider("jawari",1,0,1,0.01), hslider("curve",300,1,5000,1), hslider("thread",0.008,0,0.05,0.001), hslider("place",0.45,0.01,0.99,0.01), hslider("soft",2500,100,20000,1), 16, 0.8,
    hslider("gain",1,0,2,0.01), button("trig"));
