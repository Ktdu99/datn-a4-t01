from pathlib import Path

for name in [
    "tb_sync_fifo_count.sv",
    "tb_sync_fifo_pointer.sv"
]:

    source = Path("tb") / name

    text = source.read_text()

    changes = [
        (
            "    integer seed;",
            "    integer seed;\n"
            "    integer seed_input;"
        ),
        (
            "        random_word = $urandom(seed);",
            "        seed_input = seed;\n"
            "        random_word = $urandom(seed);"
        ),
        (
            "                RANDOM_CYCLES,\n"
            "                seed\n",
            "                RANDOM_CYCLES,\n"
            "                seed_input\n"
        ),
        (
            '$display("Random seed            : %0d", seed);',
            '$display("Random seed            : %0d", seed_input);'
        )
    ]

    for old, new in changes:
        assert text.count(old) == 1, (name, old)
        text = text.replace(old, new, 1)

    output = Path("seed_src") / name

    output.write_text(text)

    print(f"{name}: SEED_FIX_CREATED")

print("B01_SEED_PATCH_CREATED_PASS")
