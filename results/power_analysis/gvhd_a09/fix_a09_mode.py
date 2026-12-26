from pathlib import Path

p = Path("tb/tb_fifo_power_a09.sv")

s = p.read_text()

changes = [
    (
        'string workload = "streaming";',
        'integer workload = 0;'
    ),
    (
        '$value$plusargs("WORKLOAD=%s", workload)',
        '$value$plusargs("MODE=%d", workload)'
    ),
    (
        'workload != "streaming"',
        'workload != 0'
    ),
    (
        'workload != "fill_drain"',
        'workload != 1'
    ),
    (
        'workload != "idle"',
        'workload != 2'
    ),
    (
        'workload == "fill_drain"',
        'workload == 1'
    ),
    (
        'workload == "idle"',
        'workload == 2'
    ),
    (
        '"streaming": begin',
        '0: begin'
    ),
    (
        '"fill_drain": begin',
        '1: begin'
    ),
    (
        '"idle": begin',
        '2: begin'
    ),
    (
        '$display("WORKLOAD=%s", workload);',
        '''case (workload)
            0: $display("WORKLOAD=streaming");
            1: $display("WORKLOAD=fill_drain");
            2: $display("WORKLOAD=idle");
        endcase'''
    )
]

for old, new in changes:

    assert s.count(old) == 1, old

    s = s.replace(old, new)

p.write_text(s)

p = Path("scripts/run_a09_simulation.sh")

s = p.read_text()

old = 'streaming|fill_drain|idle) ;;'

new = '''streaming) FIFO_MODE=0 ;;
    fill_drain) FIFO_MODE=1 ;;
    idle) FIFO_MODE=2 ;;'''

assert s.count(old) == 1

s = s.replace(old, new)

old = '"+WORKLOAD=$FIFO_WORKLOAD"'
new = '"+MODE=$FIFO_MODE"'

assert s.count(old) == 1

s = s.replace(old, new)

p.write_text(s)

print("A09_INTEGER_MODE_FIX_PASS")
