library ieee;
use ieee.std_logic_1164.all;

entity adder_smoke is
end entity;

architecture test of adder_smoke is
    signal a, b, cin, sum, cout : std_logic;
begin
    adder: entity work.full_adder port map (
        a => a, b => b, carryIn => cin, sum => sum, carryOut => cout);

    process
    begin
        a <= '1'; b <= '0'; cin <= '0';
        wait for 30 ns;
        assert sum = '1' and cout = '0'
            report "1+0+0 expected sum=1 and carryOut=0" severity failure;

        cin <= '1';
        wait for 30 ns;
        assert sum = '0' and cout = '1'
            report "1+0+1 expected sum=0 and carryOut=1" severity failure;
        report "Full adder smoke test passed";
        wait;
    end process;
end architecture;
