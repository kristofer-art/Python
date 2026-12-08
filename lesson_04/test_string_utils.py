import pytest
from string_utils import StringUtils

string_utils = StringUtils()


# capitalize

@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("python", "Python"),
    ("Тест", "Тест"),  # строка с заглавной буквой
    ("123", "123"),  # числа как строка
    ("08 декабря 2026", "08 декабря 2026"),  # строка с пробелами
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("123abc", "123abc"),
    ("", ""),
    ("   ", "   "),
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("wrong_input", [None, [], 123])
def test_capitalize_invalid_type(wrong_input):
    with pytest.raises(AttributeError):
        string_utils.capitalize(wrong_input)


# trim

@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("   skypro", "skypro"),
    ("skypro", "skypro"),
    ("Тест", "Тест"),
    ("123", "123"),
    ("04 апреля 2023", "04 апреля 2023"),
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("", ""),
    (" ", ""),  # строка из одного пробела
    ("   ", ""),  # строка из двух пробелов
])
def test_trim_negative(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.xfail(
    reason="DEFECT-01: trim не удаляет табуляцию, см. defects.txt",
    strict=True
)
def test_trim_tab():
    assert string_utils.trim("\t skypro") == "skypro"


@pytest.mark.negative
@pytest.mark.parametrize("wrong_input", [None, [], 123])
def test_trim_invalid_type(wrong_input):
    with pytest.raises(AttributeError):
        string_utils.trim(wrong_input)


# contains

@pytest.mark.positive
@pytest.mark.parametrize("string, symbol", [
    ("SkyPro", "S"),
    ("Тест", "Т"),
    ("123", "1"),
    ("08 декабря 2026", " "),
    (" ", " "),
    ("SkyPro", "SkyPro"),
])
def test_contains_positive(string, symbol):
    assert string_utils.contains(string, symbol) is True


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol", [
    ("SkyPro", "U"),
    ("SkyPro", "s"),  # регистр учитывается
    ("", "a"),
])
def test_contains_negative(string, symbol):
    assert string_utils.contains(string, symbol) is False


@pytest.mark.xfail(
    reason="DEFECT-02: contains с пустым symbol"
           " возвращает True, см. defects.txt",
    strict=True
)
def test_contains_empty_symbol():
    assert string_utils.contains("SkyPro", "") is False


@pytest.mark.negative
def test_contains_none_input():
    with pytest.raises(AttributeError):
        string_utils.contains(None, "a")


# delete_symbol

@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "k", "SyPro"),
    ("SkyPro", "Pro", "Sky"),
    ("Тест", "с", "Тет"),
    ("123", "1", "23"),
    ("08 декабря 2026", " ", "08декабря2026"),
    ("aaabbb", "a", "bbb"),  # удаляются все вхождения
])
def test_delete_symbol_positive(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "z", "SkyPro"),
    ("", "a", ""),
    (" ", " ", ""),
])
def test_delete_symbol_negative(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
def test_delete_symbol_none_input():
    with pytest.raises(AttributeError):
        string_utils.delete_symbol(None, "a")
