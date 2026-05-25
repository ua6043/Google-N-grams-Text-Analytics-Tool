"""
File: wordData.py
Author: Umar Arif
"""

def readWordFile(fileName):
    """
    Reads a word data file and constructs a dictionary of words with their year counts.

    :param fileName: The name of the file containing word frequency data.
    :type fileName: str

    :return: A dictionary with words as keys and dictionaries mapping years from 1900 to 2008 to
             their respective counts as values. Missing years counts are represented with 0.
    :return type: dict
    """

    dict1 = {}
    with open("data/" + fileName) as f:
        dict2 = None
        for line in f:
            line = line.strip()
            if "," in line:
                if dict2 is None:
                    dict2 = {}
                    for year in range(1900, 2009):
                        dict2[year] = 0
                parts = line.split(",")
                year = int(parts[0])
                count = int(parts[1])
                dict2[year] = count
            else:
                if dict2 is not None:
                    dict1[word] = dict2
                word = line
                dict2 = None
        if dict2 is not None:
            dict1[word] = dict2
    return dict1

def totalOccurrences(word, words):
    """
    Calculates the total occurrences of a given word across all years.

    :param word: The word to calculate total occurrences for.
    :type word: str
    :param words: A dictionary with words as keys and dictionaries mapping years to counts as values.
    :type words: dict

    :return: The total number of occurrences of the word across all years (0 if word not in file).
    :return type: int
    """

    if word in words:
        total = 0
        for year in words[word]:
            total += words[word][year]
        return total
    else:
        return 0

def main():
    """
    Reads, calculates and prints the total occurrences of a word from an input file. User is prompted to
    input file name containing word frequency data and the word to calculate total occurrences for.

    :return: None
    """

    fileName = str(input("Enter word file: "))
    word = str(input("Enter word: "))
    words = readWordFile(fileName)
    total = totalOccurrences(word, words)
    print(f'Total occurrences of {word}: {total}')

if __name__ == "__main__":
    main()