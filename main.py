def main():
    import sys
    print(f"Usage: python3 {sys.argv[0]} <path_to_book>")

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")

    from stats import get_num_words
    word_num = get_num_words(sys.argv[1])
    print (f"Found {word_num} total words")

    print("--------- Character Count -------")

    from stats import sort_character_counter
    char_num = sort_character_counter(sys.argv[1])

    for char in char_num:
        if char.isalpha() == True:
            print(f"{char}: {char_num[char]}")
        else:
            continue

    print("============= END ===============")

main()