from enum import StrEnum
from typing import Any, Callable

class Color(StrEnum):
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    RESET = "\033[0m"

def build_table(table: list[dict[str, Any]], highlight_filter : dict[str, Callable[[Any], Color]] = {}) -> list[str]:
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
    
    # compute the width of each column based on the maximum length of the header and the values in that column
    column_widths = {header: max(len(str(header)), max(len(str(row.get(header, ""))) for row in table)) for header in headers}
    
    lines.append("╭─" + "─┬─".join("─" * column_widths[header] for header in headers) + "─╮")
    lines.append("│ " + " │ ".join(f"{header:{column_widths[header]}}" for header in headers) + " │")
    lines.append("┝━" + "━┿━".join("━" * column_widths[header] for header in headers) + "━┥")
    for row in table:
        row_str = "│ "
        # print("│ " + " │ ".join(f"{str(row[header]):{column_widths[header]}}" for header in headers) + " │")
        for header in headers:
            value = row.get(header, "")
            if header in highlight_filter:
                color = highlight_filter[header](value)
                row_str += f"{color}{str(value):{column_widths[header]}}\033[0m │ "
            else:
                row_str += f"{str(value):{column_widths[header]}} │ "
        lines.append(row_str.strip())
    lines.append("╰─" + "─┴─".join("─" * column_widths[header] for header in headers) + "─╯")
    
    return lines
    
    
def print_table(table: list[dict[str, Any]], highlight_filter : dict[str, Callable[[Any], Color]] = {}) -> None:
    """
    Print a table in a nice format.
    table format:
    [
        {
            "column1": value1,
            "column2": value2,
            ...
        },
        ...
    """
    lines = build_table(table, highlight_filter)
    print("\n".join(lines))