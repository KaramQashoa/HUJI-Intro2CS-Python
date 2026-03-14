import pytest
from wordsearch import read_wordlist, read_matrix, find_words

def test_read_wordlist(tmp_path):
    word_file = tmp_path / "words.txt"
    word_file.write_text("cat\ndog\napple\n")
    words = read_wordlist(str(word_file))
    assert words == ["cat", "dog", "apple"]

def test_read_matrix(tmp_path):
    matrix_file = tmp_path / "mat.txt"
    matrix_file.write_text("a,b,c\nd,e,f\ng,h,i\n")
    matrix = read_matrix(str(matrix_file))
    assert matrix == [['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']]

def test_find_words_basic():
    matrix = [
        ['c', 'a', 't'],
        ['d', 'o', 'g'],
        ['a', 'p', 'p']
    ]
    word_list = ['cat', 'dog', 'apple']
    directions = 'udlr'
    results = find_words(word_list, matrix, directions)

    found_words = dict(results)
    assert found_words['cat'] == 1
    assert found_words['dog'] == 1
    assert 'apple' not in found_words

def test_find_words_longer_than_matrix():
    matrix = [['a', 'b'], ['c', 'd']]
    word_list = ['abcdef']
    directions = 'udlr'
    result = find_words(word_list, matrix, directions)
    assert all(word != 'abcdef' for word, _ in result)


def test_find_words_repeated_multiple_times():
    matrix = [
        ['p', 'o', 'p', 'o', 'p'],
        ['p', 'o', 'p', 'o', 'p']
    ]
    word_list = ['pop']
    directions = 'r'
    result = find_words(word_list, matrix, directions)
    for word, count in result:
        if word == 'pop':
            assert count >= 2
    assert count >= 2

def test_find_words_no_matches():
    matrix = [['a', 'b'], ['c', 'd']]
    word_list = ['xyz']
    directions = 'udlr'
    result = find_words(word_list, matrix, directions)
    assert all(word != 'xyz' for word, _ in result)







