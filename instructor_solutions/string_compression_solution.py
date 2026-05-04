def compress(s: str) -> str:
    if not s:
        return s

    parts = []
    current_char = s[0]
    run_length = 1

    for char in s[1:]:
        if char == current_char:
            run_length += 1
        else:
            parts.append(current_char)
            parts.append(str(run_length))
            current_char = char
            run_length = 1

    parts.append(current_char)
    parts.append(str(run_length))

    compressed = "".join(parts)
    return compressed if len(compressed) < len(s) else s
