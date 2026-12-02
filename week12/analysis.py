import pandas as pd


def 정제(df):
    print("시작       ", len(df))
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거 ", len(df))
    df = df.drop_duplicates()
    print("중복 제거  ", len(df))
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거", len(df))
    return df


def 반별평균(df):
    return df.groupby("반")["점수"].mean()


def 과목반평균(df):
    return df.groupby(["과목", "반"])["점수"].mean()


def 반별통계(df):
    return df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)


if __name__ == "__main__":
    df = pd.read_csv("scores_2026.csv")
    df = 정제(df)
    print(sorted(df["반"].unique()))
    print(sorted(df["과목"].unique()))

    # ① 필터링
    수학 = df[df["과목"] == "수학"]
    print("수학 행 수", len(수학))

    # ② 그룹화
    print(반별평균(df))
    print(과목반평균(df))

    # ③ 통계
    print(반별통계(df))