// render OUT.f32 SECONDS RATE [label=value ...]: raw floats, channels interleaved. Labels match by prefix.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <string>
#include <vector>
#include <chrono>
#include <algorithm>
#include "faust/dsp/dsp.h"
#include "faust/gui/MapUI.h"
#include "faust/gui/meta.h"
<<includeIntrinsic>>
<<includeclass>>
int main(int argc, char** argv) {
    const int n = std::atof(argv[2])*std::atoi(argv[3]);
    static mydsp d; MapUI ui;
    d.init(std::atoi(argv[3])); d.buildUserInterface(&ui);
    std::vector<std::vector<float>> out(d.getNumOutputs(), std::vector<float>(n));
    float* p[8];
    for (int c = 0; c < d.getNumOutputs(); ++c) p[c] = out[c].data();
    d.compute(1, nullptr, p);   // one sample at rest, so that a trigger is a rise
    for (int i = 4; i < argc; ++i) {
        const std::string a = argv[i]; const auto e = a.find('=');
        ui.setParamValue(a.substr(0, e), std::atof(a.c_str() + e + 1));
    }
    const auto t = std::chrono::steady_clock::now();
    for (int i = 1; i < n; i += 64) {
        for (int c = 0; c < d.getNumOutputs(); ++c) p[c] = out[c].data() + i;
        d.compute(std::min(64, n - i), nullptr, p);
    }
    const double s = std::chrono::duration<double>(std::chrono::steady_clock::now() - t).count();
    FILE* f = std::fopen(argv[1], "wb"); for (int i = 0; i < n; ++i) for (auto& c : out) std::fwrite(&c[i], 4, 1, f); std::fclose(f);
    std::printf("%.2f\n", 100*s*std::atoi(argv[3])/n);   // % of one core
}
