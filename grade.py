# 成績計算小工具
# 功能 1：輸入多科分數，計算平均
# 功能 2：依平均給等第
# 功能 3：加權平均（各科學分數當權重），並檢查學分輸入


def parse_scores(text):
    return [float(s) for s in text.split()]


def average(scores):
    return sum(scores) / len(scores)


def check_credits(scores, credits):
    """學分數量要和科目數一樣，且每科學分要大於 0"""
    if len(credits) != len(scores):
        return f"學分數量（{len(credits)}）和科目數（{len(scores)}）不一樣"
    if any(c <= 0 for c in credits):
        return "學分必須大於 0"
    return None


def weighted_average(scores, credits):
    total = sum(s * c for s, c in zip(scores, credits))
    return total / sum(credits)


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

    text = input("請輸入各科學分數（用空白隔開，直接按 Enter 跳過）：")
    if text.strip():
        credits = parse_scores(text)
        msg = check_credits(scores, credits)
        if msg:
            print("無法計算加權平均：" + msg)
        else:
            w_avg = weighted_average(scores, credits)
            print(f"加權平均：{w_avg:.2f}（等第 {letter_grade(w_avg)}）")


if __name__ == "__main__":
    main()
