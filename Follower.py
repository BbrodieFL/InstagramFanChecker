import json
from html import escape
import unicodedata

def normalize_name(text):
    return unicodedata.normalize("NFKC", text).strip().casefold()


def main():
    with open("following.json", "r", encoding="utf-8") as file:
        data1 = json.load(file)

    with open("followers_1.json", "r", encoding="utf-8") as file2:
        data2 = json.load(file2)

    following_list = []
    follower_set = set()

    for item in data1["relationships_following"]:
        username1 = item["title"]
        following_list.append(normalize_name(username1))

    for item in data2:
        follower_set.add(normalize_name(item["string_list_data"][0]["value"]))

    # I need this to confirm if the data is accurate and passes my sniff test
    print(len(follower_set))
    print(len(following_list))
    
    not_following_me_back = []
    
    for username in following_list:
        if username not in follower_set:
            not_following_me_back.append(username)

    for username in not_following_me_back:
        print(username)


if __name__ == "__main__":
    main()
