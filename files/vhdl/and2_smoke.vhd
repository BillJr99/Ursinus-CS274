library ieee;
use ieee.std_logic_1164.all;

entity and2_smoke is
end entity;

architecture test of and2_smoke is
    signal a, b, z : std_logic;
begin
    gate: entity work.and2 port map (a => a, b => b, z => z);

    process
    begin
        a <= '1'; b <= '0';
        wait for 30 ns;
        assert z = '0' report "AND 1,0 expected z=0" severity failure;

        b <= '1';
        wait for 30 ns;
        assert z = '1' report "AND 1,1 expected z=1" severity failure;
        report "and2 smoke test passed";
        wait;
    end process;
end architecture;
