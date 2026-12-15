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
