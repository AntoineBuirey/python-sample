from typing import Any, Callable
from colors import Color, Constants


type ColorFilter = Callable[[str, str, Any], Color|None]
"""
arguments:
- label of the row
- label of the column
- value of the cell
"""

def build_table_from_list(
    table: list[list[Any]],
    has_header : bool = True,
    highlight_filters : set[ColorFilter]|None = None,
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
    
    if not highlight_filters:
        highlight_filter = set()
    
    if has_header:
        # use the first row as the header
        headers = [str(value) for value in table[0]]
        rows = [{headers[i]: value for i, value in enumerate(row)} for row in table[1:]]
    else:
        # use "Column {i}" as the header
        headers = [f"Column {i}" for i in range(len(table[0]))]
        rows = [{headers[i]: value for i, value in enumerate(row)} for row in table]
    
    return build_table(rows, highlight_filters, double_entry_table)

def build_table(
    table: list[dict[str, Any]],
    highlight_filters : set[ColorFilter]|None = None,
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
    
    if not highlight_filters:
        highlight_filters = set()
    
    headers : list[str] = []
    for row in table:
        for key in row.keys():
            if key not in headers:
                headers.append(key)
                
    lines : list[str] = []
    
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
        row_header = row.get(headers[0], "")
        for col_header in headers:
            value = row.get(col_header, "")
            color_str = "\033[0m" # default color
            for filter in highlight_filters:
                try:
                    color = filter(row_header, col_header, value)
                except Exception as e:
                    print(f"Error in highlight filter {filter}: {e}")
                    continue
                if color:
                    color_str = f"\033[38;5;{color.ansi()}m"
            row_str += f"{color_str}{str(value):{column_widths[col_header]}}\033[0m"
            if double_entry_table and col_header == headers[0]:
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
        ["", "positive", "negative", "good results"],
        ["true", 10, 2, "yes"],
        ["false", 3, 5, "no"],
    ]
    
    def highlight_false(label_row: str, label_col: str, value: Any) -> Color|None:
        if label_row == "false" \
        and isinstance(value, int) \
        and value < 4:
            return Constants.RED
    
    def highlight_true(label_row: str, label_col: str, value: Any) -> Color|None:
        if label_row == "true" \
        and isinstance(value, int) \
        and value > 4:
            return Constants.GREEN
        
    def highlight_good_results(label_row: str, label_col: str, value: Any) -> Color|None:
        if label_col == "good results" \
        and isinstance(value, str):
            if value.lower() in ["yes", "true", "ok"]:
                return Constants.BLUE
            else:
                return Constants.RED
    
    lines = build_table_from_list(table, 
                                  has_header=True,
                                  highlight_filters={highlight_false, highlight_true, highlight_good_results},
                                  double_entry_table=True)
    print("\n".join(lines))
