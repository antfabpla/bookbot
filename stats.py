def get_book_text(filepath):
    with open(filepath) as f:
        book_content = f.read()
    return book_content

def get_num_words(filepath):
    num_words = len(get_book_text(filepath).split())

    return num_words

def character_counter(filepath):
    lowercase_text = get_book_text(filepath).lower()
    characters = {}

    for char in lowercase_text:
        if char not in characters:
            characters[char] = 1
        else:
            characters[char] += 1
    
    return characters

def sort_on(items):
    return items["amount"]

def sort_character_counter(filepath):
    list_characters = []
    character_count_dict = {}
    character_count = character_counter(filepath)
    
    for char in character_count:
        list_characters.append({"character": char, "amount": character_count[char]})
    
    list_characters.sort(reverse=True, key=sort_on)

    for i in range(len(list_characters)):
        character_count_dict[list_characters[i]["character"]] = list_characters[i]["amount"]    

    return character_count_dict