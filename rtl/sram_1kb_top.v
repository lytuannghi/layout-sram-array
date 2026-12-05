`timescale 1ns / 1ps
// Reference Structural/Behavioral 1Kb (32 x 32-bit) 6T SRAM Array + 5-to-32 Row Decoder
module sram_1kb_top (
    input  wire        clk,
    input  wire        cs_n,
    input  wire        we_n,
    input  wire [4:0]  addr,
    input  wire [31:0] din,
    output reg  [31:0] dout,
    output wire        sense_valid
);
    wire [31:0] wl_dec;
    assign wl_dec = (32'd1 << addr) & {32{~cs_n}};

    reg [31:0] mem_array [0:31];
    reg        read_d1;
    assign sense_valid = read_d1;

    always @(posedge clk) begin
        read_d1 <= (~cs_n) & we_n;
        if (!cs_n) begin
            if (!we_n) begin
                mem_array[addr] <= din;
            end else begin
                dout <= mem_array[addr];
            end
        end
    end
endmodule
