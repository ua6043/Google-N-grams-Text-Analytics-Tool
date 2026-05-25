"""
File: letterFreq.py
Author: Umar Arif
"""

import wordData as wD
import matplotlib.pyplot as plt

def makeFreqDict(words):
    """
    Constructs a frequency dictionary for all lowercase English letters (a–z)
    based on total counts of words provided.

    :param words: A dictionary with words as keys and dictionaries mapping years to counts as values.
    :type words: dict

    :return: A dictionary with letters from 'a' to 'z' as keys and total frequency of each letter
             across all words.
    :return type: dict
    """

    freq = {}
    for i in range(ord('a'), ord('z') + 1):
        freq[chr(i)] = 0

    for word in words:
        total = 0
        for year in words[word]:
            total += words[word][year]
        for char in word:
            if char in freq:
                freq[char] += total
    return freq

def letterFreq(words):
    """
    Constructs a string of lowercase English letters (a–z) sorted by their
    decreasing frequency of occurrence across all words.

    :param words: A dictionary with words as keys and dictionaries mapping years to counts as values.
    :type words: dict

    :return: A string containing all letters sorted in decreasing order of frequency.
    :return type: str
    """

    freq = makeFreqDict(words)
    sorted_letters = sorted(freq, key=lambda x: freq[x], reverse=True)
    result = ""
    for letter in sorted_letters:
        result += letter
    return result

def main():
    """
    Reads input file, calculates frequency of letters, then print letters sorted by
    decreasing frequency and plots a bar chart of letter frequencies. User is prompted
    to input file name containing word frequency data.

    :return: None
    """

    fileName = str(input("Enter word file: "))
    words = wD.readWordFile(fileName)
    freq_letters= letterFreq(words)
    print(f'Letters sorted by decreasing frequency: {freq_letters}')

    freq = makeFreqDict(words)
    letters = []
    letter_counts = []
    for j in range(ord("a"), ord("z") + 1):
        letters.append(chr(j))
        letter_counts.append(freq[chr(j)])
    plt.bar(letters, letter_counts, color= "skyblue")
    plt.show()

if __name__ == "__main__":
    main()