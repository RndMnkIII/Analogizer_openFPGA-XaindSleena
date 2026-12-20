#!/bin/bash
# Simulacion con Icarus Verilog (iverilog >= 11, vvp) de la rama ntsc-480.
#   ./run_sim.sh clk            -> tb_clk_timing: estructura de lineas de XSleenaCore_CLK (57.44Hz nativo y NTSC 262/263)
#   ./run_sim.sh out i|p [HOFF VOFF]  -> tb_ntsc_out + analyze_ntsc.py: salida 480i (i) o 480p (p)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
RTL="$HERE/../../src/fpga/rtl"
S=ttl_sync
cd "$RTL"
LIBS="XSleenaCore_CLK.sv jtframe_frac_cen.v $S/ttl_74163a_sync.v $S/ttl_74161_sync.v $S/ttl_74174_sync.v $S/ttl_74273_sync.v $S/ttl_74112_sync.v $S/DFF_pseudoAsyncClrPre.v ttl/ttl_74139.v ttl/ttl_74138.v"
case "$1" in
  clk)
    for n in 0 1; do
      per=$([ $n = 0 ] && echo 20.8333 || echo 20.6887)
      iverilog -g2012 -I ttl_sync -I ttl -P tb_clk_timing.NTSC=$n -P tb_clk_timing.CLK_PERIOD=$per -o /tmp/tb_clk_$n -s tb_clk_timing "$HERE/tb_clk_timing.sv" $LIBS
      vvp /tmp/tb_clk_$n
    done ;;
  out)
    p=$([ "$2" = p ] && echo 1 || echo 0); ho=${3:-0}; vo=${4:-0}
    iverilog -g2012 -I ttl_sync -I ttl -P tb_ntsc_out.P480=$p -P tb_ntsc_out.HOFF=$ho -P tb_ntsc_out.VOFF=$vo -o /tmp/tb_out -s tb_ntsc_out "$HERE/tb_ntsc_out.sv" ../analogizer/ntsc_480_out.sv $LIBS
    vvp /tmp/tb_out +log=/tmp/ntsc_out_$2.log
    python3 "$HERE/analyze_ntsc.py" /tmp/ntsc_out_$2.log $([ $p = 1 ] && echo 480p || echo 480i) ;;
  *) echo "uso: $0 clk | out i|p [HOFF VOFF]"; exit 1 ;;
esac
