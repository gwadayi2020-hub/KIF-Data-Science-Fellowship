import random
import string


def random_user_id():
    characters = string.ascii_letters + string.digits
    return "".join(random.choices(characters, k=6))


def user_id_gen_by_user():
    character_count = int(input("Enter the number of characters per ID: "))
    id_count = int(input("Enter the number of IDs to generate: "))

    if character_count < 1 or id_count < 1:
        raise ValueError("Both inputs must be positive integers.")

    characters = string.ascii_letters + string.digits
    ids = [
        "".join(random.choices(characters, k=character_count))
        for _ in range(id_count)
    ]
    return "\n".join(ids)


def rgb_color_gen():
    red, green, blue = (random.randint(0, 255) for _ in range(3))
    return f"rgb({red},{green},{blue})"


def list_of_hexa_colors(count):
    hexadecimal_digits = "0123456789abcdef"
    return [
        "#" + "".join(random.choices(hexadecimal_digits, k=6))
        for _ in range(count)
    ]


def list_of_rgb_colors(count):
    return [rgb_color_gen() for _ in range(count)]


def generate_colors(color_type, count):
    if count < 0:
        raise ValueError("Count cannot be negative.")

    if color_type.lower() == "hexa":
        return list_of_hexa_colors(count)
    if color_type.lower() == "rgb":
        return list_of_rgb_colors(count)

    raise ValueError("Color type must be 'hexa' or 'rgb'.")


def shuffle_list(items):
    shuffled_items = items.copy()
    random.shuffle(shuffled_items)
    return shuffled_items


def unique_seven_numbers():
    return random.sample(range(10), 7)


# Examples
print(random_user_id())
print(rgb_color_gen())
print(generate_colors("hexa", 3))
print(generate_colors("rgb", 3))
print(shuffle_list([1, 2, 3, 4, 5]))
print(unique_seven_numbers())

# Uncomment to generate IDs based on user input:
# print(user_id_gen_by_user())