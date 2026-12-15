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
