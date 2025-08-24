import re
from typing import List, Dict

def clean_text(text: str) -> str:
    """Clean and normalize text content."""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Normalize line endings
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    return text.strip()

def extract_section(text: str, section_name: str) -> str:
    """Extract a specific section from markdown text."""
    pattern = rf"#{1,6}\s*{re.escape(section_name)}.*?(?=#{1,6}|\Z)"
    match = re.search(pattern, text, re.DOTALL)
    return match.group(0).strip() if match else ""

def format_markdown(text: str) -> str:
    """Format text as proper markdown."""
    # Ensure headers have space after #
    text = re.sub(r'#(\w)', r'# \1', text)
    # Ensure consistent line endings
    text = text.replace('\n\n\n', '\n\n')
    return text.strip()

def split_into_sections(text: str) -> Dict[str, str]:
    """Split markdown text into sections."""
    sections = {}
    current_section = None
    current_content = []
    
    for line in text.split('\n'):
        if line.startswith('#'):
            if current_section:
                sections[current_section] = '\n'.join(current_content).strip()
            current_section = line.lstrip('#').strip()
            current_content = []
        elif current_section:
            current_content.append(line)
    
    if current_section:
        sections[current_section] = '\n'.join(current_content).strip()
    
    return sections