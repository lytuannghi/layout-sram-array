`timescale 1ns / 1ps
module tb_sram_1kb;
    reg         clk = 0;
    reg         cs_n = 1;
    reg         we_n = 1;
    reg  [4:0]  addr = 0;
    reg  [31:0] din = 0;
    wire [31:0] dout;
    wire        sense_valid;

    always #5 clk = ~clk;

    sram_1kb_top u_dut (
        .clk(clk), .cs_n(cs_n), .we_n(we_n),
        .addr(addr), .din(din), .dout(dout), .sense_valid(sense_valid)
    );

    integer i, pass_cnt, fail_cnt;
    reg [31:0] pat;

    task wr_word;
        input [4:0] a;
        input [31:0] d;
        begin
            @(negedge clk);
            cs_n = 0; we_n = 0; addr = a; din = d;
            @(posedge clk); #1;
            cs_n = 1; we_n = 1;
        end
    endtask

    task rd_check;
        input [4:0] a;
        input [31:0] exp;
        begin
            @(negedge clk);
            cs_n = 0; we_n = 1; addr = a;
            @(posedge clk); #1;
            cs_n = 1;
            if (dout === exp && sense_valid === 1'b1) pass_cnt = pass_cnt + 1;
            else begin
                $display("[FAIL] addr=%0d got=0x%08h exp=0x%08h valid=%b", a, dout, exp, sense_valid);
                fail_cnt = fail_cnt + 1;
            end
        end
    endtask

    initial begin
        pass_cnt = 0; fail_cnt = 0;
        // March-C & Checkerboard Pattern Across All 32 Rows
        for (i = 0; i < 32; i = i + 1) begin
            pat = (i[0] ? 32'hAAAAAAAA : 32'h55555555) ^ (i * 32'h01010101);
            wr_word(i[4:0], pat);
        end
        for (i = 0; i < 32; i = i + 1) begin
            pat = (i[0] ? 32'hAAAAAAAA : 32'h55555555) ^ (i * 32'h01010101);
            rd_check(i[4:0], pat);
        end
        // Walking-1s verification on word 17
        for (i = 0; i < 32; i = i + 1) begin
            wr_word(5'd17, (32'd1 << i));
            rd_check(5'd17, (32'd1 << i));
        end
        $display("[SUMMARY] layout-sram-array: %0d passed, %0d failed", pass_cnt, fail_cnt);
        if (fail_cnt != 0) $fatal(1, "SRAM self-check failed");
        $finish;
    end
endmodule
