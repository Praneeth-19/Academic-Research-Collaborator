from abc import ABC, abstractmethod
from typing import Dict, List, Optional

class ResearchAgent(ABC):
    @abstractmethod
    def process(self, content: Dict) -> str:
        pass

class LiteratureReviewAgent(ResearchAgent):
    def process(self, content: Dict) -> str:
        """
        Process research question and citations to generate a literature review.
        """
        research_question = content.get('research_question', '')
        citations = content.get('citations', [])
        
        # Placeholder for actual literature review logic
        review = f"# Literature Review for: {research_question}\n\n"
        review += "## Summary of Existing Research\n\n"
        
        for citation in citations:
            review += f"- {citation}\n"
        
        review += "\n## Research Gaps\n\n"
        review += "- Further research is needed to address...\n"
        
        return review

class HypothesisValidatorAgent(ResearchAgent):
    def process(self, content: Dict) -> str:
        """
        Validate hypotheses based on literature review and research question.
        """
        research_question = content.get('research_question', '')
        literature_review = content.get('literature_review', '')
        
        # Placeholder for actual hypothesis validation logic
        validation = f"# Hypothesis Validation for: {research_question}\n\n"
        validation += "## Potential Hypotheses\n\n"
        validation += "1. Based on the literature review...\n"
        validation += "2. Further investigation suggests...\n\n"
        validation += "## Validation Methods\n\n"
        validation += "- Statistical analysis\n"
        validation += "- Experimental design\n"
        
        return validation

class DraftPolisherAgent(ResearchAgent):
    def process(self, content: Dict) -> str:
        """
        Polish the draft based on literature review and hypothesis validation.
        """
        research_question = content.get('research_question', '')
        literature_review = content.get('literature_review', '')
        hypothesis_validation = content.get('hypothesis_validation', '')
        
        # Extract relevant sections safely
        lit_review_content = self._extract_section(
            literature_review,
            "# Literature Review for:",
            "## Summary of Existing Research"
        )
        
        hypothesis_content = self._extract_section(
            hypothesis_validation,
            "# Hypothesis Validation for:",
            "## Potential Hypotheses"
        )
        
        # Create polished draft with all sections
        draft = f"# Research Paper Draft\n\n"
        draft += f"## Research Question\n{research_question}\n\n"
        draft += f"## Literature Review\n{lit_review_content}\n\n"
        draft += f"## Hypothesis and Validation\n{hypothesis_content}\n\n"
        
        # Add Methodology section
        draft += "## Methodology\n\n"
        draft += "### Research Design\n"
        draft += "- Study type: [Experimental/Observational/Mixed Methods]\n"
        draft += "- Data collection methods:\n"
        draft += "  - Primary data sources\n"
        draft += "  - Secondary data analysis\n"
        draft += "- Sample selection and size\n\n"
        
        draft += "### Data Analysis\n"
        draft += "- Analytical techniques employed\n"
        draft += "- Statistical methods used\n"
        draft += "- Tools and software utilized\n\n"
        
        # Add Expected Results section
        draft += "## Expected Results\n\n"
        draft += "### Primary Outcomes\n"
        draft += "- Anticipated findings based on hypothesis\n"
        draft += "- Key metrics and measurements\n\n"
        
        draft += "### Secondary Outcomes\n"
        draft += "- Additional insights expected\n"
        draft += "- Potential correlations and patterns\n\n"
        
        # Add Discussion section
        draft += "## Discussion\n\n"
        draft += "### Interpretation of Results\n"
        draft += "- Analysis of findings in context of research question\n"
        draft += "- Comparison with existing literature\n\n"
        
        draft += "### Implications\n"
        draft += "- Theoretical implications\n"
        draft += "- Practical applications\n"
        draft += "- Impact on field of study\n\n"
        
        draft += "### Limitations and Future Research\n"
        draft += "- Study limitations\n"
        draft += "- Recommendations for future research\n"
        draft += "- Potential areas of expansion\n\n"
        
        return draft
    
    def _extract_section(self, text: str, start_marker: str, end_marker: str) -> str:
        """Safely extract content between markers."""
        try:
            if start_marker in text:
                parts = text.split(start_marker)
                if len(parts) > 1:
                    content = parts[1]
                    if end_marker in content:
                        return content.split(end_marker)[0].strip()
            return ""
        except Exception:
            return ""