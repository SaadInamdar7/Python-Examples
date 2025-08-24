'''def main():
    arr = ["Saad", "Sameer", "Shabana", "Zoya"]

    try:
        for i in range(len(arr) + 1):
            print(arr[i])
    except IndexError as e:
        print(f"IndexError occured at: {e}")

if __name__ == "__main__":
    main()'''


def main():
    arr = ["Saad", "Sameer", "Shabana", "Zoya"]

    for i in range(len(arr) + 1):
        if i < len(arr):
            print(arr[i])
        else:
            print(f"Index {i} is out of range")

if __name__ == "__main__":
    main()