from textkit import (average_word_length, format_duration, most_common_word,
                     slugify, truncate, word_count)


def test_word_count():
    assert word_count("the quick brown fox") == 4


def test_average_word_length():
    assert average_word_length("hi there") == 3.5


def test_most_common_word():
    assert most_common_word("the cat and the hat") == "the"


def test_format_duration_seconds_and_minutes():
    assert format_duration(1) == "1 second"
    assert format_duration(45) == "45 seconds"
    assert format_duration(300) == "5 minutes"


def test_format_duration_hours():
    assert format_duration(7200) == "2 hours"


def test_truncate_short_text_unchanged():
    assert truncate("hello", 10) == "hello"


def test_slugify():
    assert slugify("Hello World!") == "hello-world"
