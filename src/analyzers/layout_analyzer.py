"""
Layout Analyzer: Extract layout patterns from PowerPoint files
"""

from typing import Dict, List, Any
from collections import defaultdict, Counter
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
import hashlib
import json


class LayoutAnalyzer:
    """Analyze and extract layout patterns from PPT files"""

    def __init__(self):
        self.layout_patterns = defaultdict(int)

    def analyze(self, pptx_path: str) -> Dict[str, Any]:
        """
        Main analysis method

        Args:
            pptx_path: Path to PPTX file

        Returns:
            Dictionary containing layout analysis results
        """
        try:
            prs = Presentation(pptx_path)

            features = {
                'total_slides': len(prs.slides),
                'slide_size': {
                    'width': prs.slide_width,
                    'height': prs.slide_height
                },
                'layouts': self._analyze_layouts(prs),
                'common_patterns': self._identify_common_patterns(),
                'element_statistics': self._calculate_statistics(prs)
            }

            return features

        except Exception as e:
            raise Exception(f"Failed to analyze PPT: {str(e)}")

    def _analyze_layouts(self, prs: Presentation) -> List[Dict]:
        """Extract layout information from each slide"""
        layouts = []

        for idx, slide in enumerate(prs.slides):
            elements = []

            for shape in slide.shapes:
                element_info = self._extract_element_info(shape)
                if element_info:
                    elements.append(element_info)

            # Create pattern hash for similarity grouping
            pattern_hash = self._hash_layout(elements)
            self.layout_patterns[pattern_hash] += 1

            layouts.append({
                'slide_number': idx + 1,
                'pattern_hash': pattern_hash,
                'element_count': len(elements),
                'elements': elements
            })

        return layouts

    def _extract_element_info(self, shape) -> Dict:
        """Extract information from a shape"""
        element = {
            'type': self._get_shape_type(shape),
            'position': {
                'left': shape.left,
                'top': shape.top
            },
            'size': {
                'width': shape.width,
                'height': shape.height
            }
        }

        # Additional info for text shapes
        if shape.has_text_frame:
            element['has_text'] = True
            element['text_length'] = len(shape.text)
            element['text_level'] = self._detect_text_level(shape)

        return element

    def _get_shape_type(self, shape) -> str:
        """Determine shape type"""
        if shape.has_text_frame:
            # Distinguish between title and body text
            if shape.is_placeholder:
                placeholder = shape.placeholder_format
                if placeholder.type == 1:  # Title placeholder
                    return 'title'
                elif placeholder.type == 2:  # Body placeholder
                    return 'body'
            return 'text'
        elif shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            return 'image'
        elif shape.shape_type == MSO_SHAPE_TYPE.TABLE:
            return 'table'
        elif shape.shape_type == MSO_SHAPE_TYPE.CHART:
            return 'chart'
        else:
            return 'shape'

    def _detect_text_level(self, shape) -> str:
        """Detect if text is title, subtitle, or body"""
        if not shape.has_text_frame:
            return 'none'

        text = shape.text
        if len(text) < 50:
            # Check font size if available
            try:
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        if run.font.size and run.font.size > 300000:  # ~30pt
                            return 'title'
                return 'subtitle'
            except:
                pass

        return 'body'

    def _hash_layout(self, elements: List[Dict]) -> str:
        """Create hash for layout pattern"""
        # Simplify element info for hashing
        simplified = []
        for elem in elements:
            simplified.append({
                'type': elem['type'],
                'relative_pos': (
                    elem['position']['left'] // 100000,
                    elem['position']['top'] // 100000
                )
            })

        # Sort for consistency
        simplified_str = json.dumps(sorted(simplified, key=lambda x: (x['type'], x['relative_pos'])))
        return hashlib.md5(simplified_str.encode()).hexdigest()[:8]

    def _identify_common_patterns(self) -> List[Dict]:
        """Identify most common layout patterns"""
        return [
            {
                'pattern_hash': pattern,
                'frequency': count,
                'percentage': count / sum(self.layout_patterns.values()) * 100
            }
            for pattern, count in sorted(
                self.layout_patterns.items(),
                key=lambda x: x[1],
                reverse=True
            )[:5]  # Top 5 patterns
        ]

    def _calculate_statistics(self, prs: Presentation) -> Dict:
        """Calculate overall statistics"""
        element_types = Counter()

        for slide in prs.slides:
            for shape in slide.shapes:
                shape_type = self._get_shape_type(shape)
                element_types[shape_type] += 1

        return {
            'element_types': dict(element_types),
            'avg_elements_per_slide': sum(element_types.values()) / len(prs.slides) if len(prs.slides) > 0 else 0
        }


# Example usage
if __name__ == "__main__":
    analyzer = LayoutAnalyzer()

    # Test with a sample PPT
    # results = analyzer.analyze("sample.pptx")
    # print(json.dumps(results, indent=2))

    print("LayoutAnalyzer module loaded successfully")
