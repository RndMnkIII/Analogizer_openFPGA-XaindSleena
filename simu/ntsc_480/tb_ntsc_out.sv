// Banco de pruebas extremo a extremo: XSleenaCore_CLK (NTSC_TIMING=1) + ntsc_480_out.
// Vuelca flancos de csync_n / de_out y el contenido del primer / ultimo pixel de cada linea a un log
// que analiza analyze_ntsc.py.
//   r_in = columna del pixel (0..255), g_in = numero de linea visible (0..239), b_in = 255
`timescale 1ns/10ps
module tb_ntsc_out;
  parameter real CLK_PERIOD = 20.6887;   // 48.335664 MHz
  parameter int  NFRAMES    = 5;
  parameter bit  P480       = 0;
  parameter int  HOFF       = 0;
  parameter int  VOFF       = 0;

  logic clk = 0;
  always #(CLK_PERIOD/2.0) clk = ~clk;
  logic RSTn = 0;
  logic CEN12, CEN6;
  jtframe_frac_cen #(.WC(8), .W(2)) cen (.clk(clk), .n(8'd1), .m(8'd4), .cen({CEN6, CEN12}));

  logic HCLK, HCLKn, DVCUNT, VCUNT, M4Hn, VI, IMS, HBLKn, VBLK, VBLKn, VSYNC, HSYNC, CSYNC, VSYNC2;
  logic [7:0] HN, VPOS, DVPOS; logic [1:0] HPOS; logic [5:0] DHPOS;
  logic T1n,T2n,T3n,T3,M0n,M1n,M2n,M3n,CLRn,BLKn,EDIT,EDITn,OBJCHG,OBJCHGn,OBJCLRn,RAMCLRn,OBCH;

  XSleenaCore_CLK dut (
    .clk(clk), .clk_12_cen(CEN12), .RSTn(RSTn), .P1_P2n(1'b0), .NTSC_TIMING(1'b1),
    .HCLK(HCLK), .HCLKn(HCLKn), .HN(HN), .HPOS(HPOS), .DHPOS(DHPOS), .DVCUNT(DVCUNT), .VCUNT(VCUNT), .M4Hn(M4Hn),
    .VI(VI), .VPOS(VPOS), .DVPOS(DVPOS), .IMS(IMS), .HBLKn(HBLKn), .VBLK(VBLK), .VBLKn(VBLKn),
    .VSYNC(VSYNC), .HSYNC(HSYNC), .CSYNC(CSYNC), .T1n(T1n), .T2n(T2n), .T3n(T3n), .T3(T3),
    .M0n(M0n), .M1n(M1n), .M2n(M2n), .M3n(M3n), .CLRn(CLRn), .BLKn(BLKn), .EDIT(EDIT), .EDITn(EDITn),
    .OBJCHG(OBJCHG), .OBJCHGn(OBJCHGn), .OBJCLRn(OBJCLRn), .RAMCLRn(RAMCLRn), .OBCH(OBCH), .VSYNC2(VSYNC2));

  // ---- emulacion del registro de entrada del Analogizer (CE pulso 1 clk, datos nuevos junto con CE) ----
  logic [2:0] div = 0;
  always @(posedge clk) div <= div + 3'd1;
  wire ce_raw = (div == 3'd0);

  logic CE = 0, HBL = 1, VBL = 1, hb_s = 1, vb_s = 1;
  logic [7:0] r_in = 0, g_in = 0, b_in = 8'hFF, col = 0, vl = 0;
  always @(posedge clk) begin
    CE <= ce_raw;
    if (ce_raw) begin
      hb_s <= ~HBLKn; vb_s <= ~VBLKn;
      HBL <= ~HBLKn;  VBL <= ~VBLKn;
      if (HBLKn) col <= hb_s ? 8'd0 : col + 8'd1;
      r_in <= (HBLKn && hb_s) ? 8'd0 : col + 8'd1;
      if (!(~VBLKn) && hb_s && HBLKn) vl <= vl + 8'd1;
      if (~VBLKn) vl <= 8'hFF;
      g_in <= (HBLKn && hb_s) ? ((~VBLKn) ? 8'hFF : vl + 8'd1) : vl;
    end
  end

  wire [7:0] ro, go, bo; wire cs_n, de;
  ntsc_480_out dut2 (.clk(clk), .rst(~RSTn), .mode_480p(P480), .ce_pix(CE),
    .r_in(r_in), .g_in(g_in), .b_in(b_in), .hblank_in(HBL), .vblank_in(VBL),
    .hoffset(HOFF[4:0]), .voffset(VOFF[4:0]),
    .r_out(ro), .g_out(go), .b_out(bo), .csync_n(cs_n), .de_out(de));

  // ---- log ----
  longint cyc = 0;
  logic cs_q = 1, de_q = 0, vb_q = 1;
  logic [7:0] r_q, g_q;
  int frames = 0;
  integer fd;
  string logf; initial begin if(!$value$plusargs("log=%s", logf)) logf = "/tmp/ntsc_out.log"; fd = $fopen(logf, "w"); end
  always @(posedge clk) begin
    cyc <= cyc + 1;
    cs_q <= cs_n; de_q <= de; r_q <= ro; g_q <= go; vb_q <= VBLKn;
    if (RSTn) begin
      if (cs_q != cs_n) $fdisplay(fd, "C %0d %0d", cyc, cs_n);
      if (!de_q && de)  $fdisplay(fd, "S %0d %0d %0d", cyc, ro, go);       // inicio de linea de imagen
      if (de_q && !de)  $fdisplay(fd, "E %0d %0d %0d", cyc, r_q, g_q);     // fin
      if (!vb_q && VBLKn) begin
        $fdisplay(fd, "F %0d", cyc);                                       // inicio de la zona visible del core
        frames <= frames + 1;
        if (frames == NFRAMES) begin $fclose(fd); $finish; end
      end
    end
  end
  initial begin repeat (40) @(posedge clk); RSTn = 1; #(1_000_000_000); $display("timeout"); $finish; end
endmodule
