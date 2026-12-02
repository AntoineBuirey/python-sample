from table.table import build_table
from colors import Color, Constants


def test_build_table_returns_empty_list_for_empty_input():
    assert build_table([]) == []


def test_build_table_uses_all_headers_and_pads_missing_values():
    table = [
        {"name": "Ada", "age": 3},
        {"name": "Li"},
    ]

    assert build_table(table) == [
        "╭──────┬─────╮",
        "│ name │ age │",
        "┝━━━━━━┿━━━━━┥",
        "│ Ada  │ 3   │",
        "│ Li   │     │",
        "╰──────┴─────╯",
    ]


def test_build_table_highlights_selected_columns_and_passes_missing_values():
    values = []

    def highlight(value):
        values.append(value)
        return Constants.GREEN

    result = build_table(
        [{"score": 7}, {}],
        {"score": highlight},
    )

    assert values == [7, ""]
    assert result == [
        "╭───────╮",
        "│ score │",
        "┝━━━━━━━┥",
        "│ \033[38;5;46m7    \033[0m │",
        "│ \033[38;5;46m     \033[0m │",
        "╰───────╯",
    ]
