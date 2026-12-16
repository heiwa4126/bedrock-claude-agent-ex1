# https://code.claude.com/docs/ja/agent-sdk/quickstart#create-a-buggy-file
# からコピペした、バグのあるコード。修正しないこと


def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    return user["name"].upper()
