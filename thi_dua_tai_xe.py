"""Bảng thi đua tài xế FUTA: xếp nhiều tiêu chí bằng sorted, key và tính ổn định."""

RULES = ("thi đua", "danh bạ")


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def valid_drivers(drivers):
    """Trả (list tài xế hợp lệ, list thông báo bỏ qua); điểm phải từ 0 đến 5, số chuyến không âm."""
    list = []
    messages = []
    for driver in drivers:
        code, name, trips, rating = driver
        if rating < 0 or rating > 5:
            messages.append(f"Bỏ qua {code}: điểm {rating}")
        elif trips < 0:
            messages.append(f"Bỏ qua {code}: số chuyến {trips}")
        else:
            list.append(driver)
    return list, messages


def sort_records(drivers, rule):
    """List tài xế đã xếp theo quy tắc (rule đã chuẩn hóa và hợp lệ)"""
    if rule == "thi đua":
        return sorted(drivers, key=lambda d: (-d[3], -d[2], d[0]))
    by_code = sorted(drivers, key=lambda d: d[0])
    return sorted(by_code, key=lambda d: d[1], reverse=True)


def rank_drivers(drivers, rule):
    """List mã tài xế theo quy tắc; quy tắc sai trả thông báo "Quy tắc không hợp lệ: ..."."""
    rule = normalize(rule)
    if rule not in RULES:
        return f"Quy tắc không hợp lệ: {rule}"
    codes = []
    for driver in sort_records(drivers, rule):
        codes.append(driver[0])
    return codes


def board(drivers, rule, k):
    """Bảng k dòng "1. TX098 Hưng 4.9 điểm, 61 chuyến" sau khi bỏ bản ghi lỗi, rồi các dòng "Bỏ qua ..."."""
    rule = normalize(rule)
    if rule not in RULES:
        return [f"Quy tắc không hợp lệ: {rule}"]
    valid, messages = valid_drivers(drivers)
    ranked = sort_records(valid, rule)
    lines = []
    for i in range(min(k, len(ranked))):
        code, name, trips, rating = ranked[i]
        lines.append(f"{i + 1}. {code} {name} {rating} điểm, {trips} chuyến")
    return lines + messages


if __name__ == "__main__":
    drivers = [("TX204", "Minh", 52, 4.8), ("TX117", "Khang", 61, 4.9), ("TX309", "Long", 48, 4.8),
               ("TX150", "Minh", 52, 4.8), ("TX221", "Tâm", 40, 4.6), ("TX098", "Hưng", 61, 4.9),
               ("TX999", "Phúc", 30, 5.5)]
    print("\n".join(board(drivers, "Thi đua", 4)))
    print("Danh bạ:", rank_drivers(valid_drivers(drivers)[0], " danh bạ "))
    print(board(drivers, "doanh thu", 3))
    print(len(board(drivers, "thi đua", 0)), len(board(drivers, "thi đua", 99)))