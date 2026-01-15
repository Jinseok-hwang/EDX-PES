"""
LLM Generator: Use Large Language Models to generate PPT content
"""

from typing import Dict, List, Optional
from enum import Enum
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class LLMProvider(Enum):
    """Supported LLM providers"""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    LOCAL = "local"


class LLMGenerator:
    """Generate PPT content using LLMs"""

    def __init__(
        self,
        provider: str = "openai",
        model: Optional[str] = None,
        temperature: float = 0.7
    ):
        """
        Initialize LLM Generator

        Args:
            provider: LLM provider (openai, anthropic, local)
            model: Specific model name
            temperature: Generation temperature (0-1)
        """
        self.provider = provider.lower()
        self.temperature = temperature

        # Set default models
        if model:
            self.model = model
        else:
            self.model = self._get_default_model()

        # Initialize LLM client
        self.llm = self._initialize_llm()

    def _get_default_model(self) -> str:
        """Get default model for provider"""
        defaults = {
            "openai": "gpt-4-turbo",
            "anthropic": "claude-3-5-sonnet-20241022",
            "local": "llama-3.1-70b"
        }
        return defaults.get(self.provider, "gpt-4-turbo")

    def _initialize_llm(self):
        """Initialize LLM client based on provider"""
        if self.provider == "openai":
            return self._init_openai()
        elif self.provider == "anthropic":
            return self._init_anthropic()
        elif self.provider == "local":
            return self._init_local()
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

    def _init_openai(self):
        """Initialize OpenAI client"""
        try:
            from langchain_openai import ChatOpenAI

            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in environment")

            return ChatOpenAI(
                model=self.model,
                temperature=self.temperature,
                api_key=api_key
            )
        except ImportError:
            raise ImportError("Install langchain-openai: pip install langchain-openai")

    def _init_anthropic(self):
        """Initialize Anthropic client"""
        try:
            from langchain_anthropic import ChatAnthropic

            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY not found in environment")

            return ChatAnthropic(
                model=self.model,
                temperature=self.temperature,
                api_key=api_key
            )
        except ImportError:
            raise ImportError("Install langchain-anthropic: pip install langchain-anthropic")

    def _init_local(self):
        """Initialize local LLM (future implementation)"""
        # Placeholder for local LLM implementation
        # Could use llama-cpp-python, transformers, etc.
        raise NotImplementedError("Local LLM support coming soon")

    def generate_outline(
        self,
        topic: str,
        style_context: Optional[Dict] = None,
        num_slides: Optional[int] = None
    ) -> Dict:
        """
        Generate presentation outline

        Args:
            topic: Main topic/description
            style_context: Style preferences from learned templates
            num_slides: Target number of slides

        Returns:
            Structured outline with slides
        """
        from langchain.prompts import ChatPromptTemplate
        from langchain.output_parsers import PydanticOutputParser
        from pydantic import BaseModel, Field

        # Define output structure
        class SlideContent(BaseModel):
            title: str = Field(description="Slide title")
            main_points: List[str] = Field(description="3-5 main points")
            layout_type: str = Field(description="Layout type (title_content, two_column, etc)")
            notes: Optional[str] = Field(description="Speaker notes", default=None)

        class PresentationOutline(BaseModel):
            title: str = Field(description="Presentation title")
            subtitle: Optional[str] = Field(description="Subtitle", default=None)
            slides: List[SlideContent] = Field(description="Slide contents")

        parser = PydanticOutputParser(pydantic_object=PresentationOutline)

        # Build prompt
        system_template = """You are a professional presentation designer.

Style Guidelines:
{style_guidelines}

Requirements:
- Create a logical flow (Introduction → Body → Conclusion)
- Keep 3-5 key points per slide
- Use clear, concise language
- Suggest appropriate layouts
{slide_count_instruction}

{format_instructions}
"""

        # Prepare style guidelines
        if style_context:
            style_text = f"""
- Company: {style_context.get('company', 'N/A')}
- Typical slide count: {style_context.get('avg_slides', '10-15')}
- Common layouts: {', '.join(style_context.get('common_layouts', ['title_content']))}
"""
        else:
            style_text = "- Use standard professional style"

        # Slide count instruction
        if num_slides:
            slide_instruction = f"- Create exactly {num_slides} slides"
        else:
            slide_instruction = "- Create appropriate number of slides (typically 8-15)"

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_template),
            ("user", "Create a presentation about: {topic}")
        ])

        # Generate
        chain = prompt | self.llm | parser

        try:
            result = chain.invoke({
                "topic": topic,
                "style_guidelines": style_text,
                "slide_count_instruction": slide_instruction,
                "format_instructions": parser.get_format_instructions()
            })

            return result.dict()

        except Exception as e:
            raise Exception(f"Failed to generate outline: {str(e)}")

    def expand_content(
        self,
        slide_title: str,
        main_points: List[str],
        context: Optional[str] = None
    ) -> Dict:
        """
        Expand brief points into detailed content

        Args:
            slide_title: Title of the slide
            main_points: Brief bullet points
            context: Additional context

        Returns:
            Expanded content
        """
        from langchain.prompts import ChatPromptTemplate

        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a presentation content writer.
Expand the given points into clear, professional presentation content.
Keep each point to 1-2 sentences maximum.
Make content actionable and specific."""),
            ("user", """Slide Title: {title}

Brief Points:
{points}

{context_section}

Expand these into professional presentation content.""")
        ])

        points_text = "\n".join([f"- {point}" for point in main_points])
        context_section = f"Context: {context}" if context else ""

        chain = prompt | self.llm

        try:
            result = chain.invoke({
                "title": slide_title,
                "points": points_text,
                "context_section": context_section
            })

            return {
                "title": slide_title,
                "expanded_content": result.content,
                "original_points": main_points
            }

        except Exception as e:
            raise Exception(f"Failed to expand content: {str(e)}")

    def suggest_visuals(
        self,
        slide_content: Dict
    ) -> List[Dict]:
        """
        Suggest visual elements for a slide

        Args:
            slide_content: Slide content dictionary

        Returns:
            List of visual suggestions
        """
        from langchain.prompts import ChatPromptTemplate

        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a visual design consultant for presentations.
Suggest appropriate visual elements (charts, diagrams, icons, images) for the given content.
Consider: data visualization, conceptual diagrams, supporting imagery."""),
            ("user", """Slide Title: {title}
Content: {content}

Suggest 2-3 visual elements that would enhance this slide.""")
        ])

        chain = prompt | self.llm

        try:
            result = chain.invoke({
                "title": slide_content.get('title', ''),
                "content": str(slide_content.get('main_points', []))
            })

            # Parse suggestions (simplified)
            suggestions = [
                {
                    "type": "auto",  # Could be chart, diagram, icon, image
                    "description": result.content,
                    "placement": "right"  # Default placement
                }
            ]

            return suggestions

        except Exception as e:
            print(f"Warning: Failed to suggest visuals: {str(e)}")
            return []


# Example usage
if __name__ == "__main__":
    # Example: Generate outline
    # generator = LLMGenerator(provider="openai")
    #
    # outline = generator.generate_outline(
    #     topic="AI in Healthcare: Opportunities and Challenges",
    #     style_context={"company": "HealthTech Inc.", "avg_slides": 12}
    # )
    #
    # print(outline)

    print("LLMGenerator module loaded successfully")
    print("Supported providers:", [p.value for p in LLMProvider])
