// Banco de pruebas: mide la temporizacion de video de XSleenaCore_CLK.
// Cuenta ciclos de clk (clk_sys) entre flancos de HBLKn/HSYNC/VBLKn/VSYNC y lineas por cuadro.
`timescale 1ns/10ps
module tb_clk_timing;
  parameter real CLK_PERIOD = 20.8333;   // ns (48 MHz). El test NTSC usa 20.6897
  parameter int  NFRAMES    = 6;
  parameter bit  NTSC       = 0;

  logic clk = 0;
  always #(CLK_PERIOD/2.0) clk = ~clk;

  logic RSTn = 0;
  logic CEN12, CEN6;
  jtframe_frac_cen #(.WC(8), .W(2)) cen (.clk(clk), .n(8'd1), .m(8'd4), .cen({CEN6, CEN12}));

  logic HCLK, HCLKn, DVCUNT, VCUNT, M4Hn, VI, IMS, HBLKn, VBLK, VBLKn, VSYNC, HSYNC, CSYNC, VSYNC2;
  logic [7:0] HN, VPOS, DVPOS; logic [1:0] HPOS; logic [5:0] DHPOS;
  logic T1n,T2n,T3n,T3,M0n,M1n,M2n,M3n,CLRn,BLKn,EDIT,EDITn,OBJCHG,OBJCHGn,OBJCLRn,RAMCLRn,OBCH;

  XSleenaCore_CLK dut (
    .clk(clk), .clk_12_cen(CEN12), .RSTn(RSTn), .P1_P2n(1'b0),
    .NTSC_TIMING(NTSC),
    .HCLK(HCLK), .HCLKn(HCLKn), .HN(HN), .HPOS(HPOS), .DHPOS(DHPOS), .DVCUNT(DVCUNT), .VCUNT(VCUNT), .M4Hn(M4Hn),
    .VI(VI), .VPOS(VPOS), .DVPOS(DVPOS), .IMS(IMS), .HBLKn(HBLKn), .VBLK(VBLK), .VBLKn(VBLKn),
    .VSYNC(VSYNC), .HSYNC(HSYNC), .CSYNC(CSYNC), .T1n(T1n), .T2n(T2n), .T3n(T3n), .T3(T3),
    .M0n(M0n), .M1n(M1n), .M2n(M2n), .M3n(M3n), .CLRn(CLRn), .BLKn(BLKn), .EDIT(EDIT), .EDITn(EDITn),
    .OBJCHG(OBJCHG), .OBJCHGn(OBJCHGn), .OBJCLRn(OBJCLRn), .RAMCLRn(RAMCLRn), .OBCH(OBCH), .VSYNC2(VSYNC2));

  // traza de la secuencia vertical (una vez por frame, frames 2 y 3)
  logic [7:0] vp_prev; logic vs_prev_n=1;
  always @(posedge clk) if (RSTn && !hb_q_ && HBLKn_q2) begin end
  logic hb_q_, HBLKn_q2;
  always @(posedge clk) begin hb_q_ <= HBLKn; HBLKn_q2 <= HBLKn; end
  always @(posedge clk) if (RSTn && !hb_q_ && HBLKn && (frame_no==2 || frame_no==3)) begin
    if (VPOS !== vp_prev + 8'd1 || VSYNC !== vs_prev_n || 1'b0)
      $display("  [f%0d] VPOS=%02h Qn=%b VSYNC=%b VBLKn=%b VBLK=%b alt=%b", frame_no, VPOS, dut.ic33A_Qn, VSYNC, VBLKn, VBLK, dut.ntsc_alt);
    vp_prev <= VPOS; vs_prev_n <= VSYNC;
  end

  // medidas
  longint cyc = 0, last_hb_fall = 0, last_hb_rise = 0, last_hs_fall = 0, last_hs_rise = 0;
  longint frame_start_cyc = 0;
  int lines_in_frame = 0, frame_no = 0;
  logic hb_q, hs_q, vb_q, vs_q, vs2_q;
  int vis_lines = 0, vblank_lines = 0, firq_edges = 0, nmi_like = 0;
  logic ims_q;
  longint vb_fall_cyc = 0;

  always @(posedge clk) begin
    cyc <= cyc + 1;
    hb_q <= HBLKn; hs_q <= HSYNC; vb_q <= VBLKn; vs_q <= VSYNC; ims_q <= IMS; vs2_q <= VSYNC2;
    if (RSTn) begin
      if (hb_q && !HBLKn) begin  // HBLKn: 1=visible; flanco bajada = inicio blanking H (fin de linea visible)
        if (frame_no > 0 && last_hb_fall != 0 && frame_no == 3 && lines_in_frame == 5)
          $display("H: period %0d clk, hblank width %0d clk, visible %0d clk", cyc-last_hb_fall, last_hb_rise ? (cyc-last_hb_rise) : 0, last_hb_rise ? last_hb_fall - last_hb_rise : 0);
        last_hb_fall <= cyc;
      end
      if (!hb_q && HBLKn) last_hb_rise <= cyc;
      if (hs_q && !HSYNC && frame_no == 3 && lines_in_frame == 5) $display("HSYNC fall @ %0d clk after hblank fall (period)", cyc-last_hb_fall);
      if (!hs_q && HSYNC && frame_no == 3 && lines_in_frame == 5) $display("HSYNC rise @ %0d clk after hblank fall", cyc-last_hb_fall);
      if (ims_q != IMS && IMS) firq_edges <= firq_edges + 1;
      // lineas: contamos con HBLKn
      if (!hb_q && HBLKn) begin
        lines_in_frame <= lines_in_frame + 1;
        if (VBLKn) vis_lines <= vis_lines + 1; else vblank_lines <= vblank_lines + 1;
      end
      // inicio de cuadro: flanco de subida de VBLKn (empieza zona visible)
      if (!vb_q && VBLKn) begin
        if (frame_no > 0)
          $display("FRAME %0d: %0d lineas (visibles %0d, vblank %0d), %0d clk => %0.4f Hz @%0.4f MHz clk, FIRQ edges %0d",
                   frame_no, lines_in_frame, vis_lines, vblank_lines, cyc-frame_start_cyc,
                   (1.0e9/CLK_PERIOD)/(cyc-frame_start_cyc), 1.0e3/CLK_PERIOD, firq_edges);
        frame_start_cyc <= cyc; lines_in_frame <= 0; vis_lines <= 0; vblank_lines <= 0; firq_edges <= 0;
        frame_no <= frame_no + 1;
        if (frame_no == NFRAMES) $finish;
      end
    end
  end

  initial begin
    repeat (40) @(posedge clk);
    RSTn = 1;
    #(1_000_000_000);  // 1 s max
    $display("timeout"); $finish;
  end
endmodule
