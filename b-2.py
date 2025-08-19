def main():
    """
    九九を列と行に分けて考える
    """
    # 行の繰り返し
    for i in range(1, 5):
        # 列の繰り返し
        for j in range(1, 7):
            # 行と列の掛け算
            product = i * j
            # print()関数の
            print(f"{product} ", end="")

        print("\n", end="")


if __name__ == "__main__":
    main()


def main():
    """
    九九を列と行に分けて考える
    """
    # 行の繰り返し
    for i in range(1, 13):
        # 列の繰り返し
        for j in range(1, 13):
            # 行と列の掛け算
            product = i * j
            # print()関数の
            print(f"{product} ", end="")

        print("\n", end="")


if __name__ == "__main__":
    main()
