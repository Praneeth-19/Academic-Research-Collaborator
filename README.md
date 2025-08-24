# Academic Research Collaborator

A Gradio-based application that acts as a research assistant for scholars writing academic papers. The tool helps manage research questions, citations, and notes while providing automated assistance for literature reviews, hypothesis validation, and draft polishing.

## Features

- **Project Management**
  - Create and manage multiple research projects
  - Store research questions, citations, and notes
  - Track research progress and drafts

- **Research Agents**
  - Literature Review Agent: Analyzes citations and generates structured literature reviews
  - Hypothesis Validator Agent: Helps formulate and validate research hypotheses
  - Draft Polisher Agent: Combines research components into polished paper drafts

- **Memory System**
  - Persistent storage of all research materials
  - Version tracking for drafts
  - Progress tracking across research stages

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the application:
```bash
python src/main.py
```

2. The Gradio interface will open in your default web browser
3. Create a new project or select an existing one
4. Enter your research question
5. Add citations and research notes
6. Use the research agents to:
   - Generate literature reviews
   - Validate hypotheses
   - Polish drafts
7. View and export your latest draft

## Project Structure
Academic Research Collaborator/
├── src/
│   ├── core/
│   │   ├── memory.py      # Research memory management
│   │   └── agents.py      # Research agents implementation
│   ├── utils/
│   │   └── text_processing.py  # Text processing utilities
│   └── main.py            # Main Streamlit application
├── research_memory/       # Storage for research projects
├── requirements.txt       # Project dependencies
└── README.md             # Project documentation


## Workflow

1. **Project Setup**
   - Create a new project
   - Define research question
   - Add relevant citations and notes

2. **Research Process**
   - Generate literature review
   - Validate hypotheses
   - Polish draft
   - Iterate and refine

3. **Output**
   - Export final draft
   - Review research progress
   - Access previous versions

## Future Enhancements

- Advanced natural language processing for better text analysis
- Citation format validation and automatic formatting
- Integration with academic databases
- Collaborative features for team research
- Export to various academic paper formats

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.