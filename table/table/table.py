from enum import StrEnum
from typing import Any, Callable
from colors import Color

type ColorFilter = Callable[[Any], Color]


def build_table_from_list(
    table: list[list[Any]],
    has_header : bool = True,
    highlight_filter : dict[str, ColorFilter] = {},
    double_entry_table : bool = False
) -> list[str]:
    """
    Build a table in a nice format from a list of values.
    table format:
    [
        value1,
        value2,
        ...
    ]
    """
    # format it into a "list[dict[str, Any]]", and then call build_table
    
    if has_header:
        # use the first row as the header
        headers = [str(value) for value in table[0]]
        rows = [{headers[i]: value for i, value in enumerate(row)} for row in table[1:]]
    else:
        # use "Column {i}" as the header
        headers = [f"Column {i}" for i in range(len(table[0]))]
        rows = [{headers[i]: value for i, value in enumerate(row)} for row in table]
    
    return build_table(rows, highlight_filter, double_entry_table)

def build_table(
    table: list[dict[str, Any]],
    highlight_filter : dict[str, ColorFilter] = {},
    double_entry_table : bool = False
) -> list[str]:
    """
    Build a table in a nice format.
    table format:
    [
        {
            "column1": value1,
            "column2": value2,
            ...
        },
        ...
    """
    if not table:
        return []
    
    headers : list[str] = []
    for row in table:
        for key in row.keys():
            if key not in headers:
                headers.append(key)
                
    lines : list[str] = []
    
    down_horizontal = "─┬─"
    vertical = " │ "
    vertical_horizontal = "━┿━"
    up_horizontal = "─┴─"
    
    do_down_horizontal = "─┰─"
    do_vertical = " ┃ "
    do_vertical_horizontal = "━╋━"
    do_up_horizontal = "─┸─"
    
    
    # compute the width of each column based on the maximum length of the header and the values in that column
    column_widths = {header: max(len(str(header)), max(len(str(row.get(header, ""))) for row in table)) for header in headers}
    
    if double_entry_table:
        # use thickier lines for the first vertical line only
        lines.append("╭─" + column_widths[headers[0]] * "─" + "─┰─" + "─┬─".join("─" * column_widths[header] for header in headers[1:]) + "─╮")
        lines.append("│ " + f"{headers[0]:{column_widths[headers[0]]}}" + " ┃ " + " │ ".join(f"{header:{column_widths[header]}}" for header in headers[1:]) + " │")
        lines.append("┝━" + "━" * column_widths[headers[0]] + "━╋━" + "━┿━".join("━" * column_widths[header] for header in headers[1:]) + "━┥")     
    
    else:
        lines.append("╭─" + "─┬─".join("─" * column_widths[header] for header in headers) + "─╮")
        lines.append("│ " + " │ ".join(f"{header:{column_widths[header]}}" for header in headers) + " │")
        lines.append("┝━" + "━┿━".join("━" * column_widths[header] for header in headers) + "━┥")
    
    
    
    for row in table:
        row_str = "│ "
        for header in headers:
            value = row.get(header, "")
            if header in highlight_filter:
                color = highlight_filter[header](value)
                row_str += f"\033[38;5;{color.ansi()}m{str(value):{column_widths[header]}}\033[0m"
            else:
                row_str += f"{str(value):{column_widths[header]}}"
            if double_entry_table and header == headers[0]:
                row_str += " ┃ "
            else:
                row_str += " │ "
        lines.append(row_str.strip())
    if double_entry_table:
        lines.append("╰─" + column_widths[headers[0]] * "─" + "─┸─" + "─┴─".join("─" * column_widths[header] for header in headers[1:]) + "─╯")
    else:
        lines.append("╰─" + "─┴─".join("─" * column_widths[header] for header in headers) + "─╯")
    
    return lines
    

if __name__ == "__main__":
    from colors import Constants
    # Example usage
    table = [
        ["", "positive", "negative"],
        ["true", 10, 2],
        ["false", 3, 5],
    ]
    
    lines = build_table_from_list(table, 
                                  has_header=True,
                                  highlight_filter={"score": lambda x: Constants.GREEN if x >= 8 else Constants.RED},
                                  double_entry_table=False)
    print("\n".join(lines))
