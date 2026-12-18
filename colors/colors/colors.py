#pylint: disable=line-too-long

"""
Color class for handling colors in different formats (hex, rgb, rgba, hsl, hsla)
"""

import math
from abc import ABC, abstractmethod
from typing import Union, Generator

from .names import COLOR_NAMES
class Color:
    """
    Color class for handling colors in different formats (hex, rgb, rgba, hsl, hsla, oklch)
    """
    
    class ColorValues(ABC):
        """Abstract class to hold color values"""
        @abstractmethod
        def __str__(self) -> str:
            """
            Returns:
                str: The color string representation
            """
            
        @abstractmethod
        def __repr__(self) -> str:
            """
            Returns:
                str: The color string representation
            """
        
        @abstractmethod
        def __iter__(self) -> Generator[Union[int, float], None, None]:
            """
            Returns:
                Generator[Union[int, float], None, None]: The color values
            """
        
        @abstractmethod
        def __hash__(self) -> int:
            """
            Returns:
                int: The hash of the color values
            """

    class RgbValues(ColorValues):
        """Class to hold RGB values"""
        def __init__(self, r : int, g : int, b : int, a : int = 255):
            self.r = r
            self.g = g
            self.b = b
            self.a = a

        def __str__(self):
            if self.a == 255:
                return f"rgb({self.r}, {self.g}, {self.b})"
            return f"rgba({self.r}, {self.g}, {self.b}, {self.a})"
        
        def __repr__(self):
            return f"RgbValues({self.r}, {self.g}, {self.b}, {self.a})"
        
        def __iter__(self):
            yield self.r
            yield self.g
            yield self.b
            yield self.a
            
        def __hash__(self):
            return hash((self.r, self.g, self.b, self.a))

    class HslValues(ColorValues):
        """Class to hold HSL values"""
        def __init__(self, h : float, s : float, l : float, a : float = 1):
            self.h = h
            self.s = s
            self.l = l
            self.a = a
            
        def __str__(self):
            if self.a == 1:
                return f"hsl({self.h}, {self.s * 100}%, {self.l * 100}%)"
            return f"hsla({self.h}, {self.s * 100}%, {self.l * 100}%, {self.a})"
        
        def __repr__(self):
            return f"HslValues({self.h}, {self.s}, {self.l}, {self.a})"
        
        def __iter__(self):
            yield self.h
            yield self.s
            yield self.l
            yield self.a
    
        def __hash__(self):
            return hash((self.h, self.s, self.l, self.a))

    class OklchValues(ColorValues):
        """Class to hold OKLCH values"""
        def __init__(self, l : float, c : float, h : float, a : float = 1):
            self.l = l
            self.c = c
            self.h = h
            self.a = a
            
        def __str__(self):
            if self.a == 1:
                return f"oklch({self.l}, {self.c}, {self.h})"
            return f"oklch({self.l}, {self.c}, {self.h}, {self.a})"
        
        def __repr__(self):
            return f"OklchValues({self.l}, {self.c}, {self.h}, {self.a})"
        
        def __iter__(self):
            yield self.l
            yield self.c
            yield self.h
            yield self.a
    
        def __hash__(self):
            return hash((self.l, self.c, self.h, self.a))
    
    class CmykValues(ColorValues):
        """Class to hold CMYK values"""
        def __init__(self, c : float, m : float, y : float, k : float, a : float = 1):
            self.c = c
            self.m = m
            self.y = y
            self.k = k
            self.a = a
            
        def __str__(self):
            if self.a == 1:
                return f"cmyk({self.c * 100}%, {self.m * 100}%, {self.y * 100}%, {self.k * 100}%)"
            return f"cmyk({self.c * 100}%, {self.m * 100}%, {self.y * 100}%, {self.k * 100}%, {self.a})"
        
        def __repr__(self):
            return f"CmykValues({self.c}, {self.m}, {self.y}, {self.k}, {self.a})"
        
        def __iter__(self):
            yield self.c
            yield self.m
            yield self.y
            yield self.k
            yield self.a
    
        def __hash__(self):
            return hash((self.c, self.m, self.y, self.k, self.a))


    def __init__(self, r : int, g : int, b : int, a : int = 255):
        """Initializes a Color object with RGB values
        Args:
            r (int): Red value (0-255)
            g (int): Green value (0-255)
            b (int): Blue value (0-255)
            a (int, optional): Alpha value (0-255). Defaults to 255.
        """
        if r < 0 or r > 255 or g < 0 or g > 255 or b < 0 or b > 255:
            raise ValueError(f"Invalid rgb color: {r}, {g}, {b}")
        if a < 0 or a > 255:
            raise ValueError(f"Invalid alpha value: {a}")
        self.r = r
        self.g = g
        self.b = b
        self.a = a

    @classmethod
    def from_hex(cls, hexa : str):
        """Converts a hex color string to a Color object
        Args:
            hexa (str): The hex color string (e.g. #ff0000, #f00, #ff0000ff, #f00f)
            
        Returns:
            Color: The Color object
        """
        if not hexa:
            raise ValueError("Empty hex color string")
        
        if hexa[0] == "#":
            hexa = hexa[1:]

        r, g, b, a = 0, 0, 0, 255

        if len(hexa) == 3: #RGB
            r = int(hexa[0] * 2, 16)
            g = int(hexa[1] * 2, 16)
            b = int(hexa[2] * 2, 16)
        elif len(hexa) == 4: #RGBA
            r = int(hexa[0] * 2, 16)
            g = int(hexa[1] * 2, 16)
            b = int(hexa[2] * 2, 16)
            a = int(hexa[3] * 2, 16)
        elif len(hexa) == 6: #RRGGBB
            r = int(hexa[:2], 16)
            g = int(hexa[2:4], 16)
            b = int(hexa[4:6], 16)
        elif len(hexa) == 8: #RRGGBBAA
            r = int(hexa[:2], 16)
            g = int(hexa[2:4], 16)
            b = int(hexa[4:6], 16)
            a = int(hexa[6:8], 16)
        else:
            raise ValueError(f"Invalid hex color: {hexa}")
        return cls(r, g, b, a)

    @classmethod
    def from_rgb(cls, rgb : str): # r,g,b,a or r,g,b
        """Converts a rgb color string to a Color object
        Args:
            rgb (str): The rgb color string (e.g. 255,0,0,255, 255,0,0)
            
        Returns:
            Color: The Color object
        """
        if rgb.count(",") == 3: #r,g,b,a
            r, g, b, a = rgb.split(",")
            a = int(a.strip())
        elif rgb.count(",") == 2: #r,g,b
            r, g, b = rgb.split(",")
            a = 255
        else:
            raise ValueError(f"Invalid rgb color: {rgb}")
        r = int(r.strip())
        g = int(g.strip())
        b = int(b.strip())
        if r < 0 or r > 255 or g < 0 or g > 255 or b < 0 or b > 255:
            raise ValueError(f"Invalid rgb color: {rgb}")
        if a < 0 or a > 255:
            raise ValueError(f"Invalid alpha value: {a}")
        return cls(r, g, b, a)

    @classmethod
    def from_oklch(cls, oklch : str):
        """Converts a oklch color string to a Color object
        Args:
            oklch (str): The oklch color string (e.g. 0.5,0.5,0.5,1, 0.5,0.5,0.5)
            
        Returns:
            Color: The Color object
        """
        if oklch.count(",") == 3: #l,c,h,a
            l, c, h, a = oklch.split(",")
            a = float(a.strip())
        elif oklch.count(",") == 2: #l,c,h
            l, c, h = oklch.split(",")
            a = 1
        else:
            raise ValueError(f"Invalid oklch color: {oklch}")
        l = float(l.strip())
        c = float(c.strip())
        h = float(h.strip())
        if l < 0 or l > 1 or c < 0 or c > 1 or h < 0 or h > 360:
            raise ValueError(f"Invalid oklch color: {oklch}")
        if a < 0 or a > 1:
            raise ValueError(f"Invalid alpha value: {a}")
        return cls.from_oklch_values(l, c, h, a)
    
    @classmethod
    def from_hsl(cls, hsl : str):
        """Converts a hsl color string to a Color object
        Args:
            hsl (str): The hsl color string (e.g. 0,100%,50%,1, 0,100%,50%)
            
        Returns:
            Color: The Color object
        """
        if hsl.count(",") == 3: #h,s,l,a
            h, s, l, a = hsl.split(",")
            a = float(a.strip())
        elif hsl.count(",") == 2: #h,s,l
            h, s, l = hsl.split(",")
            a = 1
        else:
            raise ValueError(f"Invalid hsl color: {hsl}")
        h = float(h.strip())
        s = float(s.strip().replace("%", "")) / 100
        l = float(l.strip().replace("%", "")) / 100
        return cls.from_hsl_values(h, s, l, a)
    
    @classmethod
    def from_hsl_values(cls, h : float, s : float, l : float, a : float = 1) -> "Color":
        """Converts hsl values to a Color object
        
        Args:
            h (float): Hue value (0-360)
            s (float): Saturation value (0-1)
            l (float): Lightness value (0-1)
            a (float, optional): Alpha value (0-1). Defaults to 1.
            
        Returns:
            Color: The Color object
        """
        if h < 0 or h > 360 or s < 0 or s > 1 or l < 0 or l > 1:
            raise ValueError(f"Invalid hsl values: {h}, {s}, {l}")
        if a < 0 or a > 1:
            raise ValueError(f"Invalid alpha value: {a}")
        # convert to rgb
        c = (1 - abs(2 * l - 1)) * s
        x = c * (1 - abs((h / 60) % 2 - 1))
        m = l - c / 2
        if h < 60:
            r, g, b = c, x, 0
        elif h < 120:
            r, g, b = x, c, 0
        elif h < 180:
            r, g, b = 0, c, x
        elif h < 240:
            r, g, b = 0, x, c
        elif h < 300:
            r, g, b = x, 0, c
        else:
            r, g, b = c, 0, x
        r = int((r + m) * 255)
        g = int((g + m) * 255)
        b = int((b + m) * 255)
        return cls(r, g, b, int(a * 255))

    @classmethod
    def from_oklch_values(cls, l : float, c : float, h : float, a : float = 1) -> "Color":
        """Converts oklch values to a Color object
        
        Args:
            l (float): Lightness value (0-1)
            c (float): Chroma value (0-1)
            h (float): Hue value (0-360)
            a (float, optional): Alpha value (0-1). Defaults to 1.
            
        Returns:
            Color: The Color object
        """
        # convert to rgb
        h_rad = math.radians(h)
        a_ = c * math.cos(h_rad)
        m = l - c / 2
        if h < 60:
            r, g, b = c, a_, 0
        elif h < 120:
            r, g, b = a_, c, 0
        elif h < 180:
            r, g, b = 0, c, a_
        elif h < 240:
            r, g, b = 0, a_, c
        elif h < 300:
            r, g, b = a_, 0, c
        else:
            r, g, b = c, 0, a_
        r = int((r + m) * 255)
        g = int((g + m) * 255)
        b = int((b + m) * 255)
        return Color(r, g, b, int(a * 255))

    @classmethod
    def from_cmyk(cls, cmyk : str):
        """Converts a cmyk color string to a Color object
        Args:
            cmyk (str): The cmyk color string (e.g. `0,100%,100%,0,1`, `0,100%,100%,0`)
            The last value is the alpha channel, if not provided, it defaults to 1 (fully opaque)
            
        Returns:
            Color: The Color object
        """
        if cmyk.count(",") == 4: #c,m,y,k,a
            c, m, y, k, a = cmyk.split(",")
            a = float(a.strip())
        elif cmyk.count(",") == 3: #c,m,y,k
            c, m, y, k = cmyk.split(",")
            a = 1
        else:
            raise ValueError(f"Invalid cmyk color: {cmyk}")
        c = float(c.strip().replace("%", "")) / 100
        m = float(m.strip().replace("%", "")) / 100
        y = float(y.strip().replace("%", "")) / 100
        k = float(k.strip().replace("%", "")) / 100
        if c < 0 or c > 1 or m < 0 or m > 1 or y < 0 or y > 1 or k < 0 or k > 1:
            raise ValueError(f"Invalid cmyk values: {c}, {m}, {y}, {k}")
        if a < 0 or a > 1:
            raise ValueError(f"Invalid alpha value: {a}")
        r = int((1 - min(1, c * (1 - k) + k)) * 255)
        g = int((1 - min(1, m * (1 - k) + k)) * 255)
        b = int((1 - min(1, y * (1 - k) + k)) * 255)
        return cls(r, g, b, int(a * 255))

    @classmethod
    def from_name(cls, name: str):
        """Converts a color name to a Color object
        Args:
            name (str): The color name (e.g. red, blue, green)
            
        Returns:
            Color: The Color object
        """
        
        if name.lower() not in COLOR_NAMES:
            raise ValueError(f"Invalid color name: {name}")
        return cls.from_hex(COLOR_NAMES[name.lower()])


    def __str__(self):
        return f"rgba({self.r}, {self.g}, {self.b}, {self.a})"

    def opposite(self) -> "Color":
        """Returns the opposite color of the current color
        Returns:
            Color: The opposite color
        """
        return Color(255 - self.r, 255 - self.g, 255 - self.b, self.a)

    def grayshade(self) -> "Color":
        """Returns the grayscale version of the current color
        Returns:
            Color: The grayscale color
        """
        gray = round(0.299 * self.r + 0.587 * self.g + 0.114 * self.b)
        return Color(gray, gray, gray, self.a)

    def black_or_white(self) -> "Color":
        """Returns black or white depending on the brightness of the color
        Returns:
            Color: The black or white color
        """
        if self.r < 200 \
        or self.g < 200 \
        or self.b < 55:
            return Color(0, 0, 0, self.a)
        return Color(255, 255, 255, self.a)

    def complementary(self) -> "Color":
        """Returns the complementary color of the current color
        Returns:
            Color: The complementary color
        """
        hsl = self.hsl()
        h = (hsl.h + 180) % 360
        return Color.from_hsl_values(h, hsl.s, hsl.l, hsl.a)


    def analogous(self, nb_colors : int = 3, angle : float = 30) -> list["Color"]:
        """Returns a list of analogous colors of the current color
        Args:
            nb_colors (int, optional): The number of analogous colors to return. Defaults to 3.
            angle (float, optional): The angle between each analogous color. Defaults to 30.
            
        Returns:
            list[Color]: The list of analogous colors
        """
        hsl = self.hsl()
        colors = []
        for i in range(nb_colors):
            h = (hsl.h + i * angle) % 360
            colors.append(Color.from_hsl_values(h, hsl.s, hsl.l, hsl.a))
        return colors
    
    def monochromatic(self, nb_colors : int = 3) -> list["Color"]:
        """Returns a list of monochromatic colors of the current color
        Args:
            nb_colors (int, optional): The number of monochromatic colors to return. Defaults to 3.
            
        Returns:
            list[Color]: The list of monochromatic colors
        """
        hsl = self.hsl()
        colors = []
        for i in range(nb_colors):
            l = max(0, min(1, hsl.l + (i - nb_colors // 2) * 0.1))
            colors.append(Color.from_hsl_values(hsl.h, hsl.s, l, hsl.a))
        return colors


    def hex(self) -> str:
        """Returns the hex color string of the current color
        Returns:
            str: The hex color string
        """
        if self.a == 255:
            return f"#{self.r:02x}{self.g:02x}{self.b:02x}"
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}{self.a:02x}"

    def rgb(self):
        """Returns the rgb color string of the current color
        Returns:
            RgbValues: The rgb color values
        """
        return self.RgbValues(self.r, self.g, self.b, self.a)
    
    def hsl(self):
        """Returns the hsl color string of the current color
        Returns:
            str: The hsl color string
        """
        r = self.r / 255
        g = self.g / 255
        b = self.b / 255
        max_c = max(r, g, b)
        min_c = min(r, g, b)
        l = (max_c + min_c) / 2
        if max_c == min_c:
            h = s = 0
        else:
            d = max_c - min_c
            s = d / (2 - max_c - min_c) if l > 0.5 else d / (max_c + min_c)
            if max_c == r:
                h = (g - b) / d + (6 if g < b else 0)
            elif max_c == g:
                h = (b - r) / d + 2
            else:
                h = (r - g) / d + 4
            h /= 6
        return self.HslValues(
            round(h * 360),
            round(s * 100) / 100,
            round(l * 100) / 100,
            round(self.a / 255 * 100) / 100
        )

    def oklch(self):
        """Returns the oklch color string of the current color
        Returns:
            str: The oklch color string
        """
        r = self.r / 255
        g = self.g / 255
        b = self.b / 255
        l = 0.4121656120 * r + 0.5362752080 * g + 0.0514575653 * b
        c = 0.2118591070 * r + 0.6807189584 * g + 0.1074065790 * b
        h = 0.0883097947 * r + 0.2818474174 * g + 0.6292464796 * b
        l = math.pow(l, 1/3)
        c = math.pow(c, 1/3)
        h = math.pow(h, 1/3)
        return self.OklchValues(
            round(l * 100) / 100,
            round(c * 100) / 100,
            round(h * 360) / 360,
            round(self.a / 255 * 100) / 100
        )

    def cmyk(self):
        """Returns the cmyk color string of the current color
        Returns:
            str: The cmyk color string
        """
        r = self.r / 255
        g = self.g / 255
        b = self.b / 255
        k = 1 - max(r, g, b)
        if k == 1:
            c = m = y = 0
        else:
            c = (1 - r - k) / (1 - k)
            m = (1 - g - k) / (1 - k)
            y = (1 - b - k) / (1 - k)
        return self.CmykValues(
            round(c * 100) / 100,
            round(m * 100) / 100,
            round(y * 100) / 100,
            round(k * 100) / 100,
            round(self.a / 255 * 100) / 100
        )

    def name(self) -> str:
        """Returns the name of the current color if it exists in the COLOR_NAMES dictionary,
        or the nearest color name if it doesn't exist.
        
        The alpha channel is ignored when looking for the color name.

        Returns:
            str: The name of the color
        """
        for name, hex in COLOR_NAMES.items():
            if self.hex() == hex:
                return name
        # find nearest color name
        nearest_name = None
        nearest_distance = float("inf")
        for name, hex in COLOR_NAMES.items():
            color = Color.from_hex(hex)
            distance = (self.r - color.r) ** 2 + (self.g - color.g) ** 2 + (self.b - color.b) ** 2
            if distance < nearest_distance:
                nearest_distance = distance
                nearest_name = name
        if nearest_name is None:
            raise ValueError(f"No nearest color name found for {self.hex()}")
        return nearest_name

    def ansi(self):
        """Returns the nearest ANSI color code of the current color
        
        use with `ESC[38;5;{ID}m` for foreground color and `ESC[48;5;{ID}m` for background color
        
        Returns:
            int: The ANSI color code
        """
        return 16 + (36 * round(self.r / 255 * 5)) + (6 * round(self.g / 255 * 5)) + round(self.b / 255 * 5)

    def __eq__(self, other : object) -> bool:
        if not isinstance(other, Color):
            return NotImplemented
        return self.r == other.r and self.g == other.g and self.b == other.b and self.a == other.a

    def __ne__(self, other : object) -> bool:
        if not isinstance(other, Color):
            return NotImplemented
        return not self.__eq__(other)

    def __add__(self, other : object) -> "Color":
        if not isinstance(other, Color):
            return NotImplemented
        r = max(0, min(255, self.r + other.r))
        g = max(0, min(255, self.g + other.g))
        b = max(0, min(255, self.b + other.b))
        a = max(0, min(255, self.a + other.a))
        return Color(r, g, b, a)

    def __sub__(self, other : object) -> "Color":
        if not isinstance(other, Color):
            return NotImplemented
        r = max(0, min(255, self.r - other.r))
        g = max(0, min(255, self.g - other.g))
        b = max(0, min(255, self.b - other.b))
        a = max(0, min(255, self.a - other.a))
        return Color(r, g, b, a)

    def __repr__(self):
        return f"\033[38;2;{self.r};{self.g};{self.b}mColor({self.r} {self.g} {self.b} {self.a})\033[0m"

    def __hash__(self):
        return hash((self.r, self.g, self.b, self.a))
    
    def format(self, fmt: str) -> str:
        """Formats the color according to the given format string.
        
        Args:
            fmt (str): The format string. Supported tags are:
                - %r: red value
                - %g: green value
                - %b: blue value
                - %a: alpha value (0-255)
                - %R: red value in hex
                - %G: green value in hex
                - %B: blue value in hex
                - %A: alpha value in hex
                - %h: hue value (0-360)
                - %s: saturation value (0-100)
                - %l: lightness value (0-100)
                - %L: lightness value in OKLCH format (0-1)
                - %C: chroma value in OKLCH format (0-1)
                - %H: hue value in OKLCH format (0-360)
                - %T: transparency value in OKLCH format (0-1)
                - %c: cyan value in CMYK format (0-1)
                - %m: magenta value in CMYK format (0-1)
                - %y: yellow value in CMYK format (0-1)
                - %k: black value in CMYK format (0-1)
        Returns:
            str: The formatted color string.
        """
        fmt = fmt.replace("%r", str(self.r))
        fmt = fmt.replace("%g", str(self.g))
        fmt = fmt.replace("%b", str(self.b))
        fmt = fmt.replace("%a", str(self.a))
        fmt = fmt.replace("%R", f"{self.r:02x}")
        fmt = fmt.replace("%G", f"{self.g:02x}")
        fmt = fmt.replace("%B", f"{self.b:02x}")
        fmt = fmt.replace("%A", f"{self.a:02x}")
        if '%h' or '%s' or '%l' in fmt:
            hsl = self.hsl()
            fmt = fmt.replace("%h", str(hsl.h))
            fmt = fmt.replace("%s", str(round(hsl.s * 100)))
            fmt = fmt.replace("%l", str(round(hsl.l * 100)))
        if '%L' or '%C' or '%H' or '%T' in fmt:
            oklch = self.oklch()
            fmt = fmt.replace("%L", str(oklch.l))
            fmt = fmt.replace("%C", str(oklch.c))
            fmt = fmt.replace("%H", str(oklch.h))
            fmt = fmt.replace("%T", str(oklch.a))
        if '%c' or '%m' or '%y' or '%k' in fmt:
            cmyk = self.cmyk()
            fmt = fmt.replace("%c", str(cmyk.c))
            fmt = fmt.replace("%m", str(cmyk.m))
            fmt = fmt.replace("%y", str(cmyk.y))
            fmt = fmt.replace("%k", str(cmyk.k))
        return fmt

