import gradio as gr
from core.memory import ResearchMemory
from core.agents import LiteratureReviewAgent, HypothesisValidatorAgent, DraftPolisherAgent

class ResearchCollaborator:
    def __init__(self):
        self.memory = ResearchMemory()
        self.lit_review_agent = LiteratureReviewAgent()
        self.hypothesis_agent = HypothesisValidatorAgent()
        self.draft_agent = DraftPolisherAgent()
        self.current_project = None

    def create_project(self, title: str, research_question: str) -> str:
        if not title:
            return "Please enter a project title."
        project = self.memory.create_project(title)
        project['research_question'] = research_question
        self.memory.save_project(title, project)
        self.current_project = title
        return f"Created project: {title} with research question: {research_question}"

    def update_research_question(self, research_question: str) -> str:
        if not self.current_project:
            return "Please select a project first."
        project = self.memory.load_project(self.current_project)
        if project:
            project['research_question'] = research_question
            self.memory.save_project(self.current_project, project)
            return f"Updated research question: {research_question}"
        return "Error updating research question."

    def get_research_question(self) -> str:
        if not self.current_project:
            return ""
        project = self.memory.load_project(self.current_project)
        return project.get('research_question', '') if project else ""

    def select_project(self, title: str) -> str:
        if not title:
            return "Please select a project."
        project = self.memory.load_project(title)
        if project:
            self.current_project = title
            return f"Selected project: {title}"
        return "Project not found."

    def add_citation(self, citation: str) -> str:
        if not self.current_project or not citation:
            return "Please select a project and enter a citation."
        self.memory.add_citation(self.current_project, citation)
        return "Citation added successfully!"

    def add_note(self, note: str) -> str:
        if not self.current_project or not note:
            return "Please select a project and enter a note."
        self.memory.add_note(self.current_project, note)
        return "Note added successfully!"

    def run_literature_review(self, research_question: str) -> str:
        if not self.current_project:
            return "Please select a project first."
        
        project = self.memory.load_project(self.current_project)
        if not project:
            return "Error loading project."

        review = self.lit_review_agent.process({
            'research_question': research_question,
            'citations': project['citations']
        })
        self.memory.add_research_progress(self.current_project, f"Literature Review: {review}")
        return review

    def run_hypothesis_validation(self, research_question: str) -> str:
        if not self.current_project:
            return "Please select a project first."
        
        project = self.memory.load_project(self.current_project)
        if not project or not project['research_progress']:
            return "Please run literature review first."

        validation = self.hypothesis_agent.process({
            'research_question': research_question,
            'literature_review': project['research_progress'][-1]['content']
        })
        self.memory.add_research_progress(self.current_project, f"Hypothesis Validation: {validation}")
        return validation

    def run_draft_polishing(self, research_question: str) -> str:
        if not self.current_project:
            return "Please select a project first."
        
        project = self.memory.load_project(self.current_project)
        if not project or len(project['research_progress']) < 2:
            return "Please complete literature review and hypothesis validation first."

        draft = self.draft_agent.process({
            'research_question': research_question,
            'literature_review': project['research_progress'][-2]['content'],
            'hypothesis_validation': project['research_progress'][-1]['content']
        })
        self.memory.add_draft(self.current_project, draft)
        return draft

    def get_latest_draft(self) -> str:
        if not self.current_project:
            return "Please select a project first."
        
        project = self.memory.load_project(self.current_project)
        if not project or not project['drafts']:
            return "No drafts available yet."
        
        return project['drafts'][-1]['content']

def create_gradio_interface():
    collaborator = ResearchCollaborator()
    
    with gr.Blocks(title="Academic Research Collaborator") as interface:
        gr.Markdown("# Academic Research Collaborator")
        gr.Markdown("This tool helps researchers organize their academic work and generate research content.")
        
        with gr.Tab("Project Management"):
            with gr.Row():
                new_project_input = gr.Textbox(label="Create New Project")
                new_research_question = gr.Textbox(
                    label="Research Question",
                    placeholder="Enter your research question",
                    lines=3
                )
                create_btn = gr.Button("Create Project")
            create_output = gr.Textbox(label="Status")
            create_btn.click(
                collaborator.create_project,
                inputs=[new_project_input, new_research_question],
                outputs=[create_output]
            )
            
            with gr.Row():
                project_select = gr.Dropdown(
                    choices=collaborator.memory.list_projects(),
                    label="Select Project"
                )
                select_btn = gr.Button("Select Project")
            select_output = gr.Textbox(label="Status")
            
            current_research_question = gr.Textbox(
                label="Current Research Question",
                lines=3,
                interactive=True
            )
            
            update_question_btn = gr.Button("Update Research Question")
            question_status = gr.Textbox(label="Status")
            
            # Update research question display when project is selected
            select_btn.click(
                fn=lambda x: [
                    collaborator.select_project(x),
                    collaborator.get_research_question()
                ],
                inputs=[project_select],
                outputs=[select_output, current_research_question]
            )
            
            # Update research question when changed
            update_question_btn.click(
                collaborator.update_research_question,
                inputs=[current_research_question],
                outputs=[question_status]
            )

        with gr.Tab("Research Input"):
            research_question = gr.Textbox(label="Research Question", lines=3)
            
            with gr.Row():
                citation_input = gr.Textbox(label="Add Citation", lines=3)
                add_citation_btn = gr.Button("Add Citation")
            citation_output = gr.Textbox(label="Status")
            add_citation_btn.click(
                collaborator.add_citation,
                inputs=[citation_input],
                outputs=[citation_output]
            )
            
            with gr.Row():
                note_input = gr.Textbox(label="Add Research Note", lines=3)
                add_note_btn = gr.Button("Add Note")
            note_output = gr.Textbox(label="Status")
            add_note_btn.click(
                collaborator.add_note,
                inputs=[note_input],
                outputs=[note_output]
            )

        with gr.Tab("Research Agents"):
            with gr.Row():
                review_btn = gr.Button("Generate Literature Review")
                review_output = gr.Markdown(label="Literature Review")
            review_btn.click(
                lambda: collaborator.run_literature_review(collaborator.get_research_question()),
                inputs=[],
                outputs=[review_output]
            )
            
            with gr.Row():
                hypothesis_btn = gr.Button("Validate Hypotheses")
                hypothesis_output = gr.Markdown(label="Hypothesis Validation")
            hypothesis_btn.click(
                lambda: collaborator.run_hypothesis_validation(collaborator.get_research_question()),
                inputs=[],
                outputs=[hypothesis_output]
            )
            
            with gr.Row():
                polish_btn = gr.Button("Polish Draft")
                polish_output = gr.Markdown(label="Polished Draft")
            polish_btn.click(
                lambda: collaborator.run_draft_polishing(collaborator.get_research_question()),
                inputs=[],
                outputs=[polish_output]
            )

        with gr.Tab("Latest Draft"):
            view_draft_btn = gr.Button("View Latest Draft")
            draft_output = gr.Markdown(label="Current Draft")
            view_draft_btn.click(
                collaborator.get_latest_draft,
                inputs=[],
                outputs=[draft_output]
            )

    return interface

if __name__ == "__main__":
    interface = create_gradio_interface()
    interface.launch()