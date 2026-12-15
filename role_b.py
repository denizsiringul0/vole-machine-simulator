def rotate_right_8(val: int, n: int) -> int:
    val = val & 0xFF
    n = n % 8
    return ((val >> n) | (val << (8 - n))) & 0xFF

def decode_instruction(instr: str) -> dict:
    instr = instr.strip().upper()
    return {
        "opcode": int(instr[0], 16),
        "r": int(instr[1], 16),
        "s": int(instr[2], 16),
        "t": int(instr[3], 16),
        "xy": int(instr[2:], 16),
    }
def execute_b_ops(opcode: int, r: int, s: int, t: int, regs: list[int]) -> bool:
    if opcode == 0x4:
        regs[t] = regs[s] & 0xFF
        return True
    if opcode == 0x5:
        regs[r] = (regs[s] + regs[t]) & 0xFF
        return True
    if opcode == 0x7:
        regs[r] = (regs[s] | regs[t]) & 0xFF
        return True
    if opcode == 0x8:
        regs[r] = (regs[s] & regs[t]) & 0xFF
        return True
    if opcode == 0x9:
        regs[r] = (regs[s] ^ regs[t]) & 0xFF
        return True
    if opcode == 0xA:
        regs[r] = rotate_right_8(regs[r], t)
        return True
    return False
def run_b_instruction(instr: str, regs: list[int]) -> bool:
    parts = decode_instruction(instr)
    return execute_b_ops(
        parts["opcode"],
        parts["r"],
        parts["s"],
        parts["t"],
        regs,
    )
def _test_b_module() -> None:
    regs = [0] * 16
    regs[1] = 0xFF
    regs[2] = 0x02

    assert run_b_instruction("5312", regs) is True
    assert regs[3] == 0x01

    assert run_b_instruction("4034", regs) is True
    assert regs[4] == 0x01

    assert run_b_instruction("7512", regs) is True
    assert regs[5] == 0xFF

    assert run_b_instruction("8612", regs) is True
    assert regs[6] == 0x02

    assert run_b_instruction("9712", regs) is True
    assert regs[7] == 0xFD

    assert run_b_instruction("A701", regs) is True
    assert regs[7] == 0xFE

    assert run_b_instruction("C000", regs) is False

    print("Module B passed the tests with succsession")


if __name__ == "__main__":
    _test_b_module()
