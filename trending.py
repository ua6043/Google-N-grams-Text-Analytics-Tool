"""
File: trending.py
Author: Umar Arif
"""

import wordData as wD

def trending(words, startYr, endYr):
    """
    Identifies the most and least trending words between two years based on their trend value.
    The trend value is calculated as the ratio of the number of times the word
    appeared in the ending year divided by the number of times the word appeared in the starting year.

    :param words: A dictionary with words as keys and dictionaries mapping years to counts as values.
    :type words: dict
    :param startYr: The starting year to calculate the trend.
    :type startYr: int
    :param endYr: The ending year to calculate the trend.
    :type endYr: int

    :return: A list of sorted tuples (in descending order) where each tuple contains a word and its trend ratio.
    :return type: list
    """

    trending_words = []
    trend = 0
    for word in words:
        if startYr in words[word] and endYr in words[word]:
            if words[word][startYr] >= 1000 and words[word][endYr] >= 1000:
                trend = words[word][endYr]/words[word][startYr]
                trending_words.append((word, trend))
    trending_words.sort(key= lambda x: x[1], reverse= True)
    return trending_words

def main():
    """
    Reads input file, calculates the trending words and displays top 10 and bottom 10 trending words.

    :return: None
    """

    fileName = str(input("Enter word file: "))
    startYr = int(input("Enter starting year: "))
    endYr = int(input("Enter ending year: "))
    words = wD.readWordFile(fileName)
    trending_words = trending(words, startYr, endYr)

    print(f'The top 10 trending words from {startYr} to {endYr} : ')
    if len(trending_words) < 10:
        for word_trend_pair in trending_words:
            print(f'{word_trend_pair[0]}')
    else:
        for i in range(0,10):
            print(f'{trending_words[i][0]}')
    print("")
    print(f'The bottom 10 trending words from {startYr} to {endYr} : ')
    if len(trending_words) < 10:
        for i in range(len(trending_words)-1, -1, -1):
            print(f'{trending_words[i][0]}')
    else:
        for i in range(len(trending_words)-1, len(trending_words)-11, -1):
            print(f'{trending_words[i][0]}')

if __name__ == "__main__":
    main()