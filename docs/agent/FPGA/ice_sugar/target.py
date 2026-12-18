#!/usr/bin/env python3

import os
import argparse

from migen import *
from migen.genlib.resetsync import AsyncResetSynchronizer

from litex.gen import *
from litex_boards.platforms import muselab_icesugar
from litex.soc.cores.clock import iCE40PLL
from litex.soc.integration.soc_core import *
from litex.soc.integration.builder import *
from litex.soc.cores.led import LedChaser

from litescope import LiteScopeAnalyzer


# CRG (Clock & Reset Generator) --------------------------------------------------------------------

class _CRG(LiteXModule):
    def __init__(self, platform, sys_clk_freq):
        self.rst    = Signal()
        self.cd_sys = ClockDomain()

        # # #

        # Clk / Rst (12 MHz input oscillator on iCESugar)
        clk12 = platform.request("clk12")

        # PLL
        self.pll = pll = iCE40PLL(primitive="SB_PLL40_PAD")
        self.comb += pll.reset.eq(self.rst)
        pll.register_clkin(clk12, 12e6)
        pll.create_clkout(self.cd_sys, sys_clk_freq, with_reset=False)
        self.specials += AsyncResetSynchronizer(self.cd_sys, ~pll.locked)
        platform.add_period_constraint(self.cd_sys.clk, 1e9 / sys_clk_freq)


# BaseSoC (CPU-less Wishbone + UARTBone + LiteScope) -----------------------------------------------

class BaseSoC(SoCMini):
    def __init__(self, sys_clk_freq=24e6, with_analyzer=True, **kwargs):
        platform = muselab_icesugar.Platform()

        # CRG --------------------------------------------------------------------------------------
        self.crg = _CRG(platform, sys_clk_freq)

        # SoCMini (No CPU, Wishbone bus controlled via UARTBone) -----------------------------------
        SoCMini.__init__(self, platform, sys_clk_freq,
            ident         = "LiteX SoC on MuseLab iCESugar (iCE40UP5K)",
            ident_version = True,
            **kwargs
        )

        # UARTBone Bridge (over onboard iCELink USB-UART at 115200 baud) ---------------------------
        self.add_uartbone(baudrate=115200)

        # Onboard RGB LEDs (Active-low on iCESugar: pins 39, 40, 41) -------------------------------
        self.leds = LedChaser(
            pads         = platform.request_all("user_led_n"),
            sys_clk_freq = sys_clk_freq,
        )

        # Example Custom Logic Counter (Replace with your RTL / Migen module) ----------------------
        self.counter = counter = Signal(16)
        self.sync += counter.eq(counter + 1)

        # LiteScope Logic Analyzer (Uses 1–2 EBR blocks on UP5K) -----------------------------------
        if with_analyzer:
            analyzer_signals = [
                counter,
                self.leds.pads,
            ]
            self.analyzer = LiteScopeAnalyzer(analyzer_signals,
                depth        = 512,
                clock_domain = "sys",
                register     = True,
                csr_csv      = "analyzer.csv"
            )


# Build --------------------------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="LiteX SoC on MuseLab iCESugar")
    parser.add_argument("--build",         action="store_true", help="Build gateware bitstream.")
    parser.add_argument("--load",          action="store_true", help="Load bitstream to board.")
    parser.add_argument("--sys-clk-freq",  default=24e6, type=float, help="System clock frequency.")
    parser.add_argument("--no-analyzer",   action="store_true", help="Disable LiteScope analyzer.")
    builder_args(parser)
    soc_core_args(parser)
    args = parser.parse_args()

    soc = BaseSoC(
        sys_clk_freq  = args.sys_clk_freq,
        with_analyzer = not args.no_analyzer,
        **soc_core_argdict(args)
    )

    builder = Builder(soc, **builder_argdict(args))
    if args.build:
        builder.build()

    if args.load:
        prog = soc.platform.create_programmer()
        prog.load_bitstream(builder.get_bitstream_filename(mode="sram"))


if __name__ == "__main__":
    main()
