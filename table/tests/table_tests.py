from table.table import Color, build_table, print_table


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
        "│ Ada  │ 3   │ ",
        "│ Li   │     │ ",
        "╰──────┴─────╯",
    ]


def test_build_table_highlights_selected_columns_and_passes_missing_values():
    values = []

    def highlight(value):
        values.append(value)
        return Color.GREEN

    result = build_table(
        [{"score": 7}, {}],
        {"score": highlight},
    )

    assert values == [7, ""]
    assert result == [
        "╭───────╮",
        "│ score │",
        "┝━━━━━━━┥",
        "│ \033[32m7    \033[0m │ ",
        "│ \033[32m     \033[0m │ ",
        "╰───────╯",
    ]


def test_print_table_prints_rendered_lines(capsys):
    print_table([{"name": "Ada"}])

    assert capsys.readouterr().out == (
        "╭──────╮\n"
        "│ name │\n"
        "┝━━━━━━┥\n"
        "│ Ada  │ \n"
        "╰──────╯\n"
    )


def test_print_table_prints_newline_for_empty_input(capsys):
    print_table([])

    assert capsys.readouterr().out == "\n"