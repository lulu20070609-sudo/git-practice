# 成績計算小工具
# 功能 1：輸入多科分數，計算平均
# 功能 2：依平均給等第


def parse_scores(text):
    return [float(s) for s in text.split()]


def average(scores):
    return sum(scores) / len(scores)


def letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def main():
    text = input("請輸入各科分數（用空白隔開）：")
    scores = parse_scores(text)
    avg = average(scores)
    print(f"平均分數：{avg:.2f}")
    print(f"等第：{letter_grade(avg)}")
    print("及格" if avg >= 60 else "不及格")


if __name__ == "__main__":
    main()
