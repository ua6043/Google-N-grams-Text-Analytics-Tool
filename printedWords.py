"""
File: printedWords.py
Author: Umar Arif
"""

import wordData as wD
import matplotlib.pyplot as plt

def printedWords(words):
    """
    Calculates the total count of printed words for each year and returns a sorted
    list of year-count pairs.

    :param words: A dictionary with words as keys and dictionaries mapping years to counts as values.
    :type words: dict

    :return: A sorted (in ascending order) list of tuples where each tuple contains the year
             and the total count of printed words for that year.
    :return type: list
    """

    year_counts = {}
    yearList = []
    for word in words:
        for year in words[word]:
            if year in year_counts:
                year_counts[year] += words[word][year]
            else:
                year_counts[year] = words[word][year]

    for year in year_counts:
        yearList.append((year, year_counts[year]))
    sorted_yearList = sorted(yearList, key= lambda x: x[0])
    return sorted_yearList

def wordsForYear(year, yearList):
    """
    Retrieves the total count of printed words for a specific year.

    :param year: The year for which to calculate the total printed words.
    :type year: int

    :return: The total count of printed words for the given year (0 if year not in list).
    :return type: int
    """

    for i in range(len(yearList)):
        if year == yearList[i][0]:
            return yearList[i][1]
    return 0

def main():
    """
    Reads input fie, calculates yearly word counts, retrieves the total count for
    a specific year and plots a line graph of word counts over years.

    :return: None
    """

    fileName = str(input("Enter word file: "))
    year = int(input("Enter year: "))
    words = wD.readWordFile(fileName)
    yearList = printedWords(words)
    total_year_count = wordsForYear(year, yearList)
    print(f'Total printed words in {year} : {total_year_count}')

    list_of_years = []
    list_of_counts = []
    for year_count_pair in yearList:
        list_of_years.append(year_count_pair[0])
        list_of_counts.append(year_count_pair[1])
    plt.plot(list_of_years, list_of_counts)
    plt.show()

if __name__ == "__main__":
    main()