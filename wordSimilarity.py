"""
File: wordSimilarity.py
Author: Umar Arif
"""

import wordData as wD

def topSimilar(words, word):
    """
    Finds the top 5 most similar words to the input word based on cosine similarity.

    :param words: A dictionary with words as keys and dictionaries mapping years to counts as values.
    :type words: dict
    :param word: The word for which similar words need to be found.
    :type word: str

    :return: A list of the top 5 most similar words, including input word itself (only input word in
             list if not in input file)
    :return type: list
    """

    if word not in words:
        return [word]

    word_vector = []
    for year in range(1900, 2009):
        if year in words[word]:
            word_vector.append(words[word][year])
        else:
            word_vector.append(0)

    vectors = []
    dict_word_list = []

    for curr_word in words:
        curr_vector = []
        for year in range(1900, 2009):
            if year in words[curr_word]:
                curr_vector.append(words[curr_word][year])
            else:
                curr_vector.append(0)
        vectors.append(curr_vector)
        dict_word_list.append(curr_word)

    word_score_pair = []
    for i in range(len(dict_word_list)):
        dot_product = 0

        for j in range(len(word_vector)):
            dot_product += word_vector[j] * vectors[i][j]
        magnitude_word = 0
        magnitude_curr = 0

        for j in range(len(word_vector)):
            magnitude_word += word_vector[j]**2
            magnitude_curr += vectors[i][j]**2

        if magnitude_word == 0 or magnitude_curr == 0:
            similarity_score = 0
        else:
            similarity_score = dot_product/((magnitude_word**0.5)*(magnitude_curr**0.5))
        word_score_pair.append((dict_word_list[i], similarity_score))

    sorted_word_score_pair = sorted(word_score_pair, key= lambda x: x[1], reverse= True)
    similar_words = []
    count = 0
    for a in range(len(sorted_word_score_pair)):
        if count < 5:
            similar_words.append(sorted_word_score_pair[a][0])
            count += 1
        else:
            break

    return similar_words


def main():
    """
    Reads input file, finds most similar words and prints them.

    :return: None
    """

    fileName = str(input("Enter word file: "))
    word = str(input("Enter word: "))
    words = wD.readWordFile(fileName)
    print("The most similar words are:")
    print(f'{topSimilar(words, word)}')

if __name__ == "__main__":
    main()