import random

def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        text = file.read()
    return text

def prepare_text(old_text):
    words = old_text.split()
    newtext = []
    for word in words:
        cleaned_word = word.strip('.,!?;:-–—"-')
        newtext.append(cleaned_word)
    return newtext


def markov_chain(words, chain_size=2):
    chain = {}
    for i in range(len(words) - chain_size):
        key = tuple(words[i:i + chain_size - 1])
        next_word = words[i + chain_size - 1]
        if key in chain:
            chain[key].append(next_word)
        else:
            chain[key] = [next_word]
    return chain

def generate_text(chain, start_word, length, chain_size=2):
    current_key = (start_word,)
    result = [start_word]
    for i in range(length - 1):
        if current_key in chain and chain[current_key]:
            next_word = random.choice(chain[current_key])
            result.append(next_word)
            if chain_size > 2:
                current_key = tuple(list(current_key[1:]) + [next_word])
            else:
                current_key = (next_word,)
        else:
            print("Ввёденного слова нет в тексте")
            return
    return ' '.join(result)


def main():
    filename = 'MarkovChainText.txt'
    try:
        text = read_file(filename)
        words = prepare_text(text)
        chain_size = 2
        chain = markov_chain(words, chain_size)
        start_word = str(input("Введите начальное слово: "))
        length = int(input("Введите размер текста: "))
        generated_text = generate_text(chain, start_word, length, chain_size=chain_size)
        print("Сгенерированный текст: ")
        print(generated_text)
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")
    except Exception:
        print("Произошла ошибка")

main()
