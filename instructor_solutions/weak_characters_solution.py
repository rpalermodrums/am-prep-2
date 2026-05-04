def number_of_weak_characters(properties: list[list[int]]) -> int:
    properties.sort(key=lambda item: (item[0], -item[1]))

    weak = 0
    max_defense_to_right = 0

    for _, defense in reversed(properties):
        if defense < max_defense_to_right:
            weak += 1
        else:
            max_defense_to_right = defense

    return weak
