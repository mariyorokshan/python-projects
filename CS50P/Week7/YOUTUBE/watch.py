import re

def main():
    print(parse(input("HTML: ")))


def parse(s):
    s = s.strip()

    if url := re.search(r'<iframe.+src="https?://(?:www\.)?youtube\.com/embed/([\w-]+)"', s):
        return f"https://youtu.be/{url.group(1)}"

    else:
        return None


if __name__ == "__main__":
    main()
