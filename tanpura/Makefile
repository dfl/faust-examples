PARTS := string-44100 string-48000 string-96000 strong tone drone-44100 drone-48000 drone-96000
.PHONY: check clean $(PARTS)
PYTHON ?= python3
INC := $(shell faust --includedir)
build/%: %.dsp tanpura.lib tests/render.cpp
	mkdir -p build && faust -I . -a tests/render.cpp $< -o build/$*.cpp && c++ -std=c++17 -O3 -I$(INC) build/$*.cpp -o $@
build/string build/body: build/%: tests/%.dsp tanpura.lib tests/render.cpp
	mkdir -p build && faust -I . -a tests/render.cpp $< -o build/$*.cpp && c++ -std=c++17 -O3 -I$(INC) build/$*.cpp -o $@
# make -j4 check runs the parts at the same time
check: $(PARTS)
$(PARTS): build/string build/body build/tanpura
	$(PYTHON) tests/check.py $@
clean:
	rm -rf build
