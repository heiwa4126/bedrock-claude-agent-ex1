# https://code.claude.com/docs/ja/agent-sdk/quickstart#python%EF%BC%88uv%EF%BC%89
# からコピペした、バグのあるコード。修正しないこと


def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    return user["name"].upper()
