"""
Font Analyzer: Extract typography information from PowerPoint files
"""

from typing import Dict, List
from collections import Counter
from pptx import Presentation
from pptx.util import Pt


class FontAnalyzer:
    """Analyze and extract font/typography patterns from PPT files"""

    def __init__(self):
        self.font_counter = Counter()
        self.size_counter = Counter()

    def analyze(self, pptx_path: str) -> Dict:
        """
        Analyze typography in PPT file

        Args:
            pptx_path: Path to PPTX file

        Returns:
            Dictionary containing typography analysis
        """
        try:
            prs = Presentation(pptx_path)

            # Analyze all text elements
            for slide in prs.slides:
                self._analyze_slide(slide)

            results = {
                'primary_font': self._get_primary_font(),
                'font_families': self._get_font_families(),
                'common_sizes': self._get_common_sizes(),
                'typography_rules': self._infer_typography_rules()
            }

            return results

        except Exception as e:
            raise Exception(f"Failed to analyze fonts: {str(e)}")

    def _analyze_slide(self, slide):
        """Analyze fonts in a single slide"""
        for shape in slide.shapes:
            if shape.has_text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        # Font name
                        if run.font.name:
                            self.font_counter[run.font.name] += len(run.text)

                        # Font size
                        if run.font.size:
                            size_pt = run.font.size.pt
                            self.size_counter[int(size_pt)] += 1

    def _get_primary_font(self) -> Dict:
        """Get most used font"""
        if not self.font_counter:
            return {'name': 'Unknown', 'usage': 0}

        most_common = self.font_counter.most_common(1)[0]
        total = sum(self.font_counter.values())

        return {
            'name': most_common[0],
            'usage_count': most_common[1],
            'usage_percentage': (most_common[1] / total * 100) if total > 0 else 0
        }

    def _get_font_families(self) -> List[Dict]:
        """Get all font families used"""
        total = sum(self.font_counter.values())

        families = []
        for font, count in self.font_counter.most_common(5):
            families.append({
                'name': font,
                'usage_count': count,
                'usage_percentage': (count / total * 100) if total > 0 else 0
            })

        return families

    def _get_common_sizes(self) -> Dict:
        """Get common font sizes by category"""
        if not self.size_counter:
            return {
                'title': None,
                'subtitle': None,
                'body': None
            }

        # Sort sizes
        sorted_sizes = sorted(self.size_counter.keys(), reverse=True)

        # Heuristic categorization
        title_size = sorted_sizes[0] if len(sorted_sizes) > 0 else None
        subtitle_size = sorted_sizes[1] if len(sorted_sizes) > 1 else title_size
        body_size = sorted_sizes[-1] if len(sorted_sizes) > 2 else subtitle_size

        return {
            'title': title_size,
            'subtitle': subtitle_size,
            'body': body_size,
            'all_sizes': [
                {
                    'size': size,
                    'count': count,
                    'category': self._categorize_size(size)
                }
                for size, count in sorted(
                    self.size_counter.items(),
                    key=lambda x: x[1],
                    reverse=True
                )
            ]
        }

    def _categorize_size(self, size: int) -> str:
        """Categorize font size"""
        if size >= 36:
            return 'title'
        elif size >= 24:
            return 'subtitle'
        elif size >= 14:
            return 'body'
        else:
            return 'caption'

    def _infer_typography_rules(self) -> Dict:
        """Infer typography rules from patterns"""
        common_sizes = self._get_common_sizes()
        primary_font = self._get_primary_font()

        rules = {
            'title': {
                'font': primary_font['name'],
                'size': common_sizes['title'],
                'style': 'bold'  # Default assumption
            },
            'body': {
                'font': primary_font['name'],
                'size': common_sizes['body'],
                'style': 'regular'
            },
            'consistency': self._check_consistency()
        }

        return rules

    def _check_consistency(self) -> Dict:
        """Check font usage consistency"""
        if not self.font_counter:
            return {'score': 0, 'assessment': 'No data'}

        # If 1-2 fonts used, high consistency
        num_fonts = len(self.font_counter)
        primary_usage = self._get_primary_font()['usage_percentage']

        if num_fonts <= 2 and primary_usage > 70:
            score = 'high'
        elif num_fonts <= 3 and primary_usage > 50:
            score = 'medium'
        else:
            score = 'low'

        return {
            'score': score,
            'num_fonts': num_fonts,
            'primary_dominance': primary_usage,
            'recommendation': self._get_consistency_recommendation(score)
        }

    def _get_consistency_recommendation(self, score: str) -> str:
        """Get recommendation based on consistency score"""
        if score == 'high':
            return "Excellent font consistency. Maintain current approach."
        elif score == 'medium':
            return "Good consistency. Consider reducing to 2 font families."
        else:
            return "Too many fonts. Limit to 2-3 font families for better consistency."


# Example usage
if __name__ == "__main__":
    analyzer = FontAnalyzer()

    # Test with a sample PPT
    # results = analyzer.analyze("sample.pptx")
    # print(results)

    print("FontAnalyzer module loaded successfully")
