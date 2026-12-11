def main():
    answer = input()
    print(convert(answer))

def convert(answer):
    answer = answer.replace(":)","🙂")
    answer = answer.replace(":(","🙁")
    return answer


main()