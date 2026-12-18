# Project Context: iCE40 FPGA Development (OSS CAD Suite + LiteX)

## Hardware & Toolchain Environment
- **Target Architecture:** Lattice iCE40 (specify exact part/package in `target.py`, e.g., `lp8k-cm81` or `up5k-sg48`).
- **Toolchain:** OSS CAD Suite (`yosys`, `nextpnr-ice40`, `icepack`, `icetime`, `verilator`, `iverilog`, `openFPGALoader`) and Python **LiteX / Migen**.
- **Environment Check:** Before running EDA commands, verify `which yosys` and `python3 -c "import litex"`. If missing, remind the user to source the OSS CAD Suite `environment` script and activate the LiteX virtual environment.

## Coding Standards
- **LiteX / Migen:**
  - Use Migen `Module` classes with explicit `comb` and `sync` domains.
  - Expose control/status registers using `CSRStorage` and `CSRStatus` from `litex.soc.interconnect.csr`.
  - Use `litex.soc.interconnect.stream` (`Endpoint`) for data pipelines rather than ad-hoc valid/ready signals.
- **Pure Verilog / SystemVerilog (if wrapping external IP):**
  - Strictly synthesizable RTL only (no `#delay` in RTL, no `initial` blocks for synthesis except ROM initialization).
  - Active-high synchronous resets (`if (rst)`) to match Migen's default `sys` clock domain.
  - Explicit bit-widths on all literals and signals to pass `verilator -Wall`.

## Mandatory Verification Workflow
Never run synthesis (`nextpnr-ice40`) on unverified logic. Follow this exact loop:
1. **Lint:** For raw Verilog, run `verilator --lint-only -Wall <file.v>`. For LiteX/Migen, run `python3 <module>.py` to verify elaboration and Verilog generation without errors.
2. **Simulate:** Write a self-checking testbench (Migen `run_simulation` or `iverilog`/`vvp`). The testbench **must** fail with a non-zero exit code (`assert` in Python or `$fatal(1, ...)` in Verilog) if expected outputs do not match.
3. **Build & Timing Check:** Run `make build` (which invokes LiteX with `--toolchain=icestorm --build`). Parse `build/<board>/gateware/<top>.rpt` from `nextpnr-ice40` and report:
   - Logic cell (`ICESTORM_LC`) and Block RAM (`ICESTORM_RAM`) utilization.
   - Achieved `Max frequency` vs. target `sys_clk_freq`. If timing fails, pipeline critical combinational paths before proceeding.
4. **Hardware Flashing (Safety Rule):** Do **not** run `make flash` or `openFPGALoader` automatically unless the user explicitly asks to program the board in the current prompt.
