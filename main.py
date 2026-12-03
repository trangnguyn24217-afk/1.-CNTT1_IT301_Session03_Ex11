DIGITS = "0123456789"


def digits_value(digits):
    if digits == "":
        return None
    last_digit = digits[-1]
    if last_digit not in DIGITS:
        return None
    last_value = DIGITS.index(last_digit)
    rest = digits[:-1]
    if rest == "":
        return last_value
    rest_value = digits_value(rest)
    if rest_value is None:
        return None
    return rest_value * 10 + last_value


def parse_amount(text):
    text = text.strip()
    if text.endswith("đ"):
        text = text[:-1].strip()
    groups = text.split(".")
    if len(groups) == 1:
        return digits_value(text)
    amount = 0
    for position, group in enumerate(groups):
        if position == 0:
            valid_length = 1 <= len(group) <= 3
        else:
            valid_length = len(group) == 3
        group_value = digits_value(group)
        if not valid_length or group_value is None:
            return None
        amount = amount * 1000 + group_value
    return amount


def total_amounts(texts):
    if len(texts) == 0:
        return (0, 0)
    rest_total, rest_invalid = total_amounts(texts[1:])
    amount = parse_amount(texts[0])
    if amount is None:
        return (rest_total, rest_invalid + 1)
    return (rest_total + amount, rest_invalid)


if __name__ == "__main__":
    for text in ["50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."]:
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))