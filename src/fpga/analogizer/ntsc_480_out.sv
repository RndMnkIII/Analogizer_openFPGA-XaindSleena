// ntsc_480_out.sv  --  480i / 480p NTSC output stage for the Xain'd Sleena core (Analogizer)
//
// Author: @RndMnkIII (core), stage written for the ntsc-480 branch.
//
// WHAT IT DOES
//   The core runs in the "NTSC exact" timing hack (see NTSC_TIMING in XSleenaCore_CLK.sv and PLL_NTSC in core_top.sv):
//     line rate  fH = 4.5 MHz / 286 = 15734.2657 Hz   (core line = 3072 clk_sys, clk_sys = 48.335664 MHz)
//     frames of 262 and 263 lines, alternating (VBLANK 22 / 23 lines), 525 lines every two frames = 59.94006 Hz.
//   This stage takes the pixel stream of the core (256 visible pixels, 240 lines, 15.7kHz) and produces:
//     480i : one output line per core line (15734 Hz), 525 lines / frame, two interlaced fields (263 + 262 lines),
//            SMPTE 170M / ITU-R BT.470 composite sync: equalizing pulses, serrated vertical sync, half line offset
//            of the second field. Both fields show the same 240 core lines.
//     480p : every core line is sent twice (31468.5 Hz line rate), 6 line vertical sync (inverted horizontal sync
//            pulses, as in SMPTE 293M / ITU-R BT.1358), 524/526 lines per frame (average 525).
//   The sync is generated here from the line grid of the core, NOT copied from the core sync: standard pulse widths,
//   porches and blanking are produced regardless of what the arcade timing looks like.
//
// PICTURE
//   256 core pixels are stretched to 5 clk_sys per pixel in 480p (10 in 480i): 1280 of the 1536 clocks of a 480p line,
//   83.3% of the line = the 4:3 picture of the 720 sample active area (26.67 us). It is centered in the active area
//   (centre at 35.6 us from the start of sync, as in CEA-861). Vertically the 240 lines fill the 480 active lines.
//   Outside the picture the output is black (de_out = 0). hoffset / voffset (OSD, Start + D-pad) move the picture:
//   positive hoffset = to the left, positive voffset = up (same sense as jtframe_resync, which moves the sync).
//
// LATENCY: the picture is delayed one core line (ping-pong line buffer) + 3 clocks of RAM / output registers.
//
// TIMING (clk_sys cycles, 20.69 ns)                  480i (line = 3072)            480p (line = 1536)
//   horizontal sync (low)                            227 (4.70 us)                 111 (2.30 us)
//   equalizing pulse (480i only)                     111 (2.30 us)
//   serration (480i), high part of broad pulse       227 (4.70 us)
//   picture start (relative to sync start)           441 (9.12 us)                 221 (4.57 us)
//   picture width                                    2560 (52.96 us)               1280 (26.48 us)
//   front porch (end of picture to next sync)        71  (1.47 us)                 35  (0.72 us)
//
// VERTICAL (core lines, V = number of VBLANK lines of the frame, 22 or 23, predicted: frames alternate)
//   picture = the 240 lines that follow the VBLANK, read one line late.
//   480i: serration starts 18 lines (F1, V=23) or 17.5 lines (F2, V=22) before the first picture line, so the second
//         field starts half a line earlier, as in a real 525 line signal. 3 equalizing lines before, 3 after.
//   480p: vertical sync (6 lines) starts 36 output lines (18 core lines) before the first picture line.
//   The field / frame length differences (262/263 lines) are absorbed by the front porch.
//
`default_nettype none

module ntsc_480_out (
    input  wire        clk,            // clk_sys (48.335664 MHz in NTSC exact mode)
    input  wire        rst,            // active high
    input  wire        mode_480p,      // 0 = 480i, 1 = 480p
    input  wire        ce_pix,         // pixel clock enable of the core (clk/8)
    input  wire [7:0]  r_in,
    input  wire [7:0]  g_in,
    input  wire [7:0]  b_in,
    input  wire        hblank_in,      // 1 = blanking
    input  wire        vblank_in,      // 1 = blanking
    input  wire signed [4:0] hoffset,  // core pixels, > 0 moves the picture to the left
    input  wire signed [4:0] voffset,  // core lines, > 0 moves the picture up
    output reg  [7:0]  r_out,
    output reg  [7:0]  g_out,
    output reg  [7:0]  b_out,
    output reg         csync_n,        // composite sync, active low
    output reg         de_out          // 1 inside the picture window
);

    localparam [10:0] HALF  = 11'd1536;   // clk per half core line (= one 480p line)

    // 480i
    localparam [10:0] HS_I  = 11'd227;    // 4.70 us horizontal sync / serration high part
    localparam [10:0] EQ_I  = 11'd111;    // 2.30 us equalizing pulse
    localparam [11:0] PIC_I = 12'd441;    // picture start, from line start
    // 480p
    localparam [10:0] HS_P  = 11'd111;    // 2.30 us
    localparam [10:0] PIC_P = 11'd221;    // picture start, from line start

    //--------------------------------------------------------------------------
    // Line start detection (falling edge of HBLANK at the pixel enable) and line buffer writing
    //--------------------------------------------------------------------------
    reg        hb_q   = 1'b1;
    reg        ls_pre = 1'b0;     // line start seen (this clock)
    reg        vb_ls  = 1'b1;     // VBLANK at the line start
    reg        wsel   = 1'b0;     // line buffer being written
    reg  [7:0] wcol   = 8'd0;

    wire       line_start_now = ce_pix & hb_q & ~hblank_in;
    wire [7:0] wcol_n         = hb_q ? 8'd0 : (wcol + 8'd1);
    wire       we             = ce_pix & ~hblank_in;
    wire [8:0] waddr          = {hb_q ? ~wsel : wsel, wcol_n};
    wire [23:0] wdata         = vblank_in ? 24'd0 : {r_in, g_in, b_in};

    always @(posedge clk) begin
        ls_pre <= 1'b0;
        if (ce_pix) begin
            hb_q <= hblank_in;
            if (~hblank_in) begin
                wcol <= wcol_n;
                if (hb_q) wsel <= ~wsel;      // new line: swap buffers
            end
            if (line_start_now) begin
                ls_pre <= 1'b1;
                vb_ls  <= vblank_in;
            end
        end
    end

    wire rsel = ~wsel;                         // buffer holding the previous line

    (* ramstyle = "M10K" *) reg [23:0] lb [0:511];
    reg [23:0] rdata;
    reg  [8:0] raddr;
    always @(posedge clk) begin
        if (we) lb[waddr] <= wdata;
        rdata <= lb[raddr];
    end

    //--------------------------------------------------------------------------
    // Position inside the line: t (0..3071) and x/hh (half line)
    //--------------------------------------------------------------------------
    reg [11:0] t  = 12'd0;
    reg [10:0] x  = 11'd0;
    reg        hh = 1'b0;
    always @(posedge clk) begin
        if (ls_pre) begin
            t <= 12'd0; x <= 11'd0; hh <= 1'b0;
        end else begin
            t <= t + 12'd1;
            if (x == HALF - 11'd1) begin
                x  <= 11'd0;
                hh <= ~hh;
            end else begin
                x <= x + 11'd1;
            end
        end
    end

    //--------------------------------------------------------------------------
    // Frame structure, one count per core line
    //   s      : core lines since the first VBLANK line of the frame
    //   v_cur  : VBLANK lines of this frame (22 / 23), predicted: frames alternate
    //   v_meas : VBLANK lines measured in the last frame
    //   pic_row: the buffer being read holds a visible line (the previous line was visible)
    //--------------------------------------------------------------------------
    reg  [9:0] s      = 10'd0;
    reg        vb_q   = 1'b1;
    reg  [4:0] v_cur  = 5'd22;
    reg  [4:0] v_meas = 5'd23;
    reg        pic_row = 1'b0;

    wire [4:0] v_pred = (v_meas == 5'd23) ? 5'd22 : 5'd23;
    wire       frame_start = vb_ls & ~vb_q;
    wire       vis_start   = ~vb_ls & vb_q;

    always @(posedge clk) begin
        if (rst) begin
            s <= 10'd0; vb_q <= 1'b1; v_cur <= 5'd22; v_meas <= 5'd23; pic_row <= 1'b0;
        end else if (ls_pre) begin
            vb_q    <= vb_ls;
            pic_row <= ~vb_q;                      // previous line was visible
            if (frame_start) begin
                s     <= 10'd0;
                v_cur <= v_pred;
            end else begin
                s <= s + 10'd1;
            end
            if (vis_start) v_meas <= s[4:0] + 5'd1; // first visible line: s + 1 = number of VBLANK lines
        end
    end

    //--------------------------------------------------------------------------
    // Vertical sync position (half lines for 480i, output lines for 480p)
    //--------------------------------------------------------------------------
    wire signed [11:0] vo    = {{7{voffset[4]}}, voffset};
    wire        [10:0] twoN  = {4'd0, v_cur, 1'b0} + 11'd480;                 // 2 x (V + 240)
    wire signed [11:0] v1    = {6'd0, v_cur, 1'b0} + 12'sd2;                   // 2 x (V + 1) = picture start
    // 480i: first equalizing pulse = picture start - 36 (-35 when V = 22) - 6
    wire signed [11:0] ui_s  = v1 - 12'sd42 + ((v_cur == 5'd22) ? 12'sd1 : 12'sd0) + (vo <<< 1);
    // 480p: first vertical sync line = picture start - 36
    wire signed [11:0] up_s  = v1 - 12'sd36 + (vo <<< 1);
    wire signed [11:0] ref_s = mode_480p ? up_s : ui_s;
    wire        [10:0] ref_u = ref_s[11] ? (ref_s[10:0] + twoN) :
                               ((ref_s[10:0] >= twoN) ? (ref_s[10:0] - twoN) : ref_s[10:0]);
    wire        [10:0] u     = {s, hh};                                         // 2 s + hh
    wire        [11:0] d_raw = {1'b0, u} - {1'b0, ref_u};
    wire        [10:0] d     = d_raw[11] ? (d_raw[10:0] + twoN) : d_raw[10:0];

    //--------------------------------------------------------------------------
    // Composite sync (combinational, active high "low" = sync)
    //--------------------------------------------------------------------------
    reg cs_low;
    always @(*) begin
        if (!mode_480p) begin
            if (d < 11'd6 || (d >= 11'd12 && d < 11'd18))
                cs_low = (x < EQ_I);                    // equalizing pulses, every half line
            else if (d < 11'd12)
                cs_low = (x < (HALF - HS_I));           // serrated vertical sync: broad pulses
            else
                cs_low = ~hh & (x < HS_I);              // horizontal sync, once per line
        end else begin
            if (d < 11'd6)
                cs_low = (x >= HS_P);                   // vertical sync: inverted horizontal sync
            else
                cs_low = (x < HS_P);
        end
    end

    //--------------------------------------------------------------------------
    // Picture window: column generator
    //--------------------------------------------------------------------------
    wire signed [11:0] ho     = {{7{hoffset[4]}}, hoffset};
    wire signed [11:0] ho10   = (ho <<< 3) + (ho <<< 1);
    wire signed [11:0] ho5    = (ho <<< 2) + ho;
    wire        [11:0] t0_i   = PIC_I - ho10;
    wire        [11:0] t0_p   = {1'b0, PIC_P} - ho5;
    wire        start_i       = (t == t0_i);
    wire        start_p       = ({1'b0, x} == t0_p);
    wire        pic_start     = pic_row & (mode_480p ? start_p : start_i);
    wire        line_end      = ls_pre | (mode_480p & (x == HALF - 11'd1));
    wire [3:0]  pl_m1         = mode_480p ? 4'd4 : 4'd9;

    reg        pic_run = 1'b0;
    reg  [7:0] col     = 8'd0;
    reg  [3:0] sub     = 4'd0;
    always @(posedge clk) begin
        if (rst || line_end) begin
            pic_run <= 1'b0;
        end else if (pic_start) begin
            pic_run <= 1'b1; col <= 8'd0; sub <= 4'd0;
        end else if (pic_run) begin
            if (sub == pl_m1) begin
                sub <= 4'd0;
                if (col == 8'd255) pic_run <= 1'b0;
                else col <= col + 8'd1;
            end else begin
                sub <= sub + 4'd1;
            end
        end
    end

    //--------------------------------------------------------------------------
    // Output pipeline (2 stages)
    //--------------------------------------------------------------------------
    // pic_run -> raddr (1) -> rdata (2) -> r_out (3): picture flag and sync are delayed to match the RAM read
    reg pic_run_1 = 1'b0, pic_run_2 = 1'b0, cs_1 = 1'b0, cs_2 = 1'b0;
    always @(posedge clk) begin
        raddr     <= {rsel, col};
        pic_run_1 <= pic_run;
        pic_run_2 <= pic_run_1;
        cs_1      <= cs_low;
        cs_2      <= cs_1;
        r_out     <= pic_run_2 ? rdata[23:16] : 8'd0;
        g_out     <= pic_run_2 ? rdata[15:8]  : 8'd0;
        b_out     <= pic_run_2 ? rdata[7:0]   : 8'd0;
        de_out    <= pic_run_2;
        csync_n   <= ~cs_2;
    end

endmodule
