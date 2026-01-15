"""
Color Extractor: Extract color palettes from PowerPoint files
"""

from typing import Dict, List, Tuple
from collections import Counter
from pptx import Presentation
from pptx.enum.dml import MSO_FILL
from pptx.util import RGBColor


class ColorExtractor:
    """Extract and analyze color schemes from PPT files"""

    def __init__(self):
        self.color_counter = Counter()

    def extract(self, pptx_path: str, top_n: int = 5) -> Dict:
        """
        Extract color palette from PPT file

        Args:
            pptx_path: Path to PPTX file
            top_n: Number of top colors to return

        Returns:
            Dictionary containing color analysis
        """
        try:
            prs = Presentation(pptx_path)

            # Extract colors from all slides
            for slide in prs.slides:
                self._extract_from_slide(slide)

            # Get top colors
            top_colors = self._get_top_colors(top_n)

            return {
                'primary_colors': top_colors,
                'color_count': len(self.color_counter),
                'total_color_instances': sum(self.color_counter.values()),
                'color_distribution': self._calculate_distribution(top_colors)
            }

        except Exception as e:
            raise Exception(f"Failed to extract colors: {str(e)}")

    def _extract_from_slide(self, slide):
        """Extract colors from a single slide"""
        for shape in slide.shapes:
            # Background/Fill color
            if shape.fill.type == MSO_FILL.SOLID:
                try:
                    color_rgb = shape.fill.fore_color.rgb
                    if color_rgb:
                        hex_color = self._rgb_to_hex(color_rgb)
                        self.color_counter[hex_color] += 1
                except:
                    pass

            # Text colors
            if shape.has_text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        try:
                            color_rgb = run.font.color.rgb
                            if color_rgb:
                                hex_color = self._rgb_to_hex(color_rgb)
                                self.color_counter[hex_color] += 1
                        except:
                            pass

            # Line colors
            if shape.line.fill.type == MSO_FILL.SOLID:
                try:
                    color_rgb = shape.line.color.rgb
                    if color_rgb:
                        hex_color = self._rgb_to_hex(color_rgb)
                        self.color_counter[hex_color] += 1
                except:
                    pass

    def _rgb_to_hex(self, rgb: RGBColor) -> str:
        """Convert RGB to hex color code"""
        return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}".upper()

    def _hex_to_rgb(self, hex_color: str) -> Tuple[int, int, int]:
        """Convert hex to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def _get_top_colors(self, n: int) -> List[Dict]:
        """Get top N most used colors"""
        top_colors = []

        for color, count in self.color_counter.most_common(n):
            rgb = self._hex_to_rgb(color)
            top_colors.append({
                'hex': color,
                'rgb': rgb,
                'count': count,
                'color_family': self._identify_color_family(rgb)
            })

        return top_colors

    def _identify_color_family(self, rgb: Tuple[int, int, int]) -> str:
        """Identify general color family"""
        r, g, b = rgb

        # Grayscale
        if abs(r - g) < 30 and abs(g - b) < 30 and abs(b - r) < 30:
            if r < 50:
                return 'black'
            elif r > 200:
                return 'white'
            else:
                return 'gray'

        # Primary colors
        max_val = max(r, g, b)
        if max_val == r and r > g + 50 and r > b + 50:
            return 'red'
        elif max_val == g and g > r + 50 and g > b + 50:
            return 'green'
        elif max_val == b and b > r + 50 and b > g + 50:
            return 'blue'

        # Secondary colors
        if r > 150 and g > 150 and b < 100:
            return 'yellow'
        elif r > 150 and b > 150 and g < 100:
            return 'magenta'
        elif g > 150 and b > 150 and r < 100:
            return 'cyan'

        # Orange/Brown
        if r > g > b and g > 100:
            return 'orange'

        return 'mixed'

    def _calculate_distribution(self, top_colors: List[Dict]) -> List[Dict]:
        """Calculate percentage distribution of colors"""
        total = sum(self.color_counter.values())

        return [
            {
                'color': color['hex'],
                'percentage': (color['count'] / total * 100) if total > 0 else 0
            }
            for color in top_colors
        ]

    def suggest_complementary_colors(self, primary_colors: List[Dict]) -> List[str]:
        """Suggest complementary colors based on color theory"""
        complementary = []

        for color in primary_colors[:3]:  # Use top 3 colors
            rgb = color['rgb']
            # Simple complementary: invert RGB
            comp_rgb = (255 - rgb[0], 255 - rgb[1], 255 - rgb[2])
            comp_hex = f"#{comp_rgb[0]:02x}{comp_rgb[1]:02x}{comp_rgb[2]:02x}".upper()
            complementary.append(comp_hex)

        return complementary


# Example usage
if __name__ == "__main__":
    extractor = ColorExtractor()

    # Test with a sample PPT
    # results = extractor.extract("sample.pptx")
    # print(results)

    print("ColorExtractor module loaded successfully")
