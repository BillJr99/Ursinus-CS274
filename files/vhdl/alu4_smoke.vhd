library ieee;
use ieee.std_logic_1164.all;

entity alu4_smoke is
end entity;

architecture test of alu4_smoke is
    signal a, result : std_logic_vector(3 downto 0);
    signal cout, overflow : std_logic;
begin
    alu: entity work.ALU4 port map (
        a => a, b => "0001", ALUOp => "10", bInvert => '0',
        result => result, CarryOut => cout, overflow => overflow, less => open);

    process
    begin
        a <= "0111";
        wait for 30 ns;
        assert result = "1000" and cout = '0' and overflow = '1'
            report "0111+0001 expected 1000, carryOut=0, overflow=1" severity failure;

        a <= "1111";
        wait for 30 ns;
        assert result = "0000" and cout = '1' and overflow = '0'
            report "1111+0001 expected 0000, carryOut=1, overflow=0" severity failure;
        report "4-bit ALU smoke test passed";
        wait;
    end process;
end architecture;
