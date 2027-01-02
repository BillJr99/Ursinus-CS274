library ieee;
use ieee.std_logic_1164.all;

entity alu1_smoke is
end entity;

architecture test of alu1_smoke is
    signal op : std_logic_vector(1 downto 0);
    signal z, cout : std_logic;
begin
    alu: entity work.alu1bit port map (
        a => '1', b => '0', carryin => '1', bInvert => '0', op => op,
        z => z, carryout => cout, zero => open, less => open, overflow => open);

    process
    begin
        op <= "01";
        wait for 30 ns;
        assert z = '1' report "OR 1,0 expected z=1" severity failure;

        op <= "10";
        wait for 30 ns;
        assert z = '0' and cout = '1'
            report "ADD 1+0+1 expected z=0 and carryout=1" severity failure;
        report "1-bit ALU smoke test passed";
        wait;
    end process;
end architecture;
