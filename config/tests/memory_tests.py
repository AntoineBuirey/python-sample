import pytest
from typing import Any
from config.config import MemoryConfig


@pytest.mark.parametrize(
    "initial, key, expected",
    [
        ({"foo": 123}, "foo", 123),
        ({"foo": "bar"}, "foo", "bar"),
        ({"foo": True}, "foo", True),
        ({"foo": 1.5}, "foo", 1.5),
        ({"foo": {"bar": 42}}, "foo.bar", 42),
        ({"foo": {"bar": {"baz": "qux"}}}, "foo.bar.baz", "qux"),
        ({"foo": "${bar}", "bar": 99}, "foo", "99"),
        ({"foo": "${bar}", "bar": "${baz}", "baz": 7}, "foo", "7"),
        ({"foo": ["bar", "baz"]}, "foo.0", "bar"),
        ({"foo": [{"bar": 1}, {"baz": 2}]}, "foo.1.baz", 2),
    ],
    ids=[
        "get_simple_int",
        "get_simple_str",
        "get_simple_bool",
        "get_simple_float",
        "get_nested",
        "get_deep_nested",
        "get_reference",
        "get_nested_reference",
        "get_list_element",
        "get_nested_list_element"
    ]
)
def test_get_happy(initial, key, expected):
    # Arrange

    config = MemoryConfig(initial)

    # Act

    result = config.get(key)

    # Assert

    assert result == expected

@pytest.mark.parametrize(
    "initial, key, default, set_if_not_found, expected",
    [
        ({}, "foo", 42, False, 42),
        ({}, "foo", 42, True, 42),
        (None, "foo", 42, False, 42),
        (None, "foo", 42, True, 42),
        ({}, "foo.bar", 99, True, 99),
        ({}, "foo.bar", 99, False, 99),
    ],
    ids=[
        "get_default_no_set",
        "get_default_and_set",
        "get_default_no_set_none",
        "get_default_and_set_none",
        "get_default_and_set_nested",
        "get_default_no_set_nested"
        ]
)
def test_get_edge_cases(initial, key, default, set_if_not_found, expected):
    # Arrange

    config = MemoryConfig(initial)

    # Act & Assert

    if set_if_not_found:
        result = config.get(key, default=default, set_if_not_found=set_if_not_found)
        assert result == expected
        assert config.get(key) == default
    else:
        result = config.get(key, default=default, set_if_not_found=set_if_not_found)
        assert result == expected
        assert key not in config._config

@pytest.mark.parametrize(
    "initial, key",
    [
        ({}, "foo"),
        ({"foo": ["bar", "baz"]}, "foo.bar.baz"),
        ({"foo": 123}, "bar"),
        ({"foo": 123}, "foo.bar"),
        ({"foo": {"bar": 1}}, "foo"),
    ],
    ids=[
        "get_missing_no_default",
        "get_on_non_dict",
        "get_inexistant_key",
        "get_inexistant_subkey",
        "get_on_non_dict_nested"
    ]
)
def test_get_errors(initial, key):
    # Arrange

    config = MemoryConfig(initial)

    # Act & Assert

    with pytest.raises(KeyError):
        config.get(key)



@pytest.mark.parametrize(
    "initial, key, value, expected",
    [
        ({}, "foo", 123, 123),
        ({}, "foo.bar", "baz", "baz"),
        ({"foo": {"bar": 1}}, "foo.bar", 2, 2),
        ({}, "foo.bar.baz", 7, 7),
        ({"foo": []}, "foo.0", "bar", "bar"),
        ({"foo": ["baz", "qux"]}, "foo.0", "bar", "bar"),
        ({"foo": [{"bar": 1}]}, "foo.0.bar", 2, 2),
        ({}, "foo.1.baz", "qux", "qux"),
    ],
    ids=[
        "set_simple",
        "set_nested",
        "set_overwrite",
        "set_deep_nested",
        "set_list_element",
        "set_list_element_overwrite",
        "set_nested_list_element",
        "set_list_element_nested"
    ]
)
def test_set_happy(initial, key, value, expected):
    # Arrange

    config = MemoryConfig(initial)

    # Act

    config.set(key, value)

    # Assert

    assert config.get(key) == expected
    
@pytest.mark.parametrize(
    "initial, key, value",
    [
        ({"foo": 1}, "foo.bar", "baz"),
        ({"foo": []}, "foo.bar.baz", "baz"),
    ],
    ids=[
        "set_on_non_dict",
        "set_on_non_dict_list"
        
    ]
)
def test_set_errors(initial, key, value):
    # Arrange

    config = MemoryConfig(initial)

    # Act & Assert

    with pytest.raises(KeyError):
        config.set(key, value)
        
@pytest.mark.parametrize(
    "initial, key, value, test_id",
    [
        ({"foo": 1}, "foo.bar", "baz", "set_on_non_dict"),
    ],
    ids=["set_on_non_dict"]
)
def test_set_edge_cases(initial, key, value, test_id):
    # Arrange

    config = MemoryConfig(initial)

    # Act

    with pytest.raises(KeyError):
        config.set(key, value)


@pytest.mark.parametrize(
    "initial, key",
    [
        ({"foo": 1}, "foo"),
        ({"foo": {"bar": 2}}, "foo.bar"),
        ({"foo": {"bar": {"baz": 3}}}, "foo.bar.baz"),
        ({"foo": ["bar", "baz"]}, "foo.0"),
        ({"foo": ["bar", {"baz": 1}]}, "foo.1.baz"),
    ],
    ids=[
        "remove_simple",
        "remove_nested",
        "remove_deep_nested",
        "remove_list_element",
        "remove_nested_list_element"
    ]
)
def test_remove_happy(initial, key):
    # Arrange

    config = MemoryConfig(initial)

    # Act

    config.remove(key)

    # Assert

    assert key not in config._config

@pytest.mark.parametrize(
    "initial, key, test_id",
    [
        ({}, "foo", "remove_missing"),
        ({"foo": {"bar": 1}}, "bar.foo", "remove_missing_nested"),
        ({"foo": {"bar": 1}}, "foo.baz", "remove_missing_nested_2"),
        ({"foo": 1}, "foo.bar", "remove_on_non_dict"),
    ],
    ids=["remove_missing", "remove_missing_nested", "remove_missing_nested_2", "remove_on_non_dict"]
)
def test_remove_errors(initial, key, test_id):
    # Arrange

    config = MemoryConfig(initial)

    # Act & Assert

    with pytest.raises(KeyError):
        config.remove(key)


def test_set_reference():
    # Arrange

    config = MemoryConfig({
        "foo": "${bar}",
        "bar": 42,
        "baz" : {
            "qux": "${foo}",
            "value": 69
        },
        "test": "${baz.value}",
        "complex": "${baz.value}.01"
    })

    # Assert

    assert config.get("foo") == "42"
    assert config.get("bar") == 42
    assert config.get("baz.qux") == "42"
    assert config.get("test") == "69"
    assert config.get("complex") == "69.01"


@pytest.mark.parametrize(
    "initial, key, expected",
    [
        ({"foo": 1}, "foo", True),
        ({"foo": {"bar": 2}}, "foo.bar", True),
        ({"foo": {"bar": {"baz": 3}}}, "foo.bar.baz", True),
        ({"foo": ["bar", "baz"]}, "foo.0", True),
        ({"foo": ["bar", {"baz": 1}]}, "foo.1.baz", True),
        ({"foo": 1}, "bar", False),
        ({"foo": {"bar": 2}}, "foo.baz", False),
        ({"foo": {"bar": {"baz": 3}}}, "foo.bar.qux", False),
        ({"foo": ["bar", "baz"]}, "foo.2", False),
        ({"foo": ["bar", {"baz": 1}]}, "foo.1.qux", False),
        ({"foo": ["bar"]}, "foo.1.qux", False),
    ],
    ids=[
        "contains_simple",
        "contains_nested",
        "contains_deep_nested",
        "contains_list_element",
        "contains_nested_list_element",
        "not_contains_simple",
        "not_contains_nested",
        "not_contains_deep_nested",
        "not_contains_list_element",
        "not_contains_nested_list_element",
        "not_contains_list_element_out_of_bounds"
    ]
)
def test_contains(initial, key, expected):
    config = MemoryConfig(initial)

    result = key in config

    assert result == expected