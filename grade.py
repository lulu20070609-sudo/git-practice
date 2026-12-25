# 成績計算小工具
# 功能 1：輸入多科分數，計算平均


def parse_scores(text):
    return [float(s) for s in text.split()]


def average(scores):
    return sum(scores) / len(scores)


def main():
    text = input("請輸入各科分數（用空白隔開）：")
    scores = parse_scores(text)
    print(f"平均分數：{average(scores):.2f}")


if __name__ == "__main__":
    main()
