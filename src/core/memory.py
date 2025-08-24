import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class ResearchMemory:
    def __init__(self, storage_path: str = "research_memory"):
        self.storage_path = storage_path
        os.makedirs(storage_path, exist_ok=True)
    
    def create_project(self, title: str) -> Dict:
        """Create a new research project."""
        project = {
            "title": title,
            "created_at": datetime.now().isoformat(),
            "research_question": "",
            "citations": [],
            "notes": [],
            "drafts": [],
            "research_progress": []
        }
        self._save_project(title, project)
        return project
    
    def load_project(self, title: str) -> Optional[Dict]:
        """Load an existing research project."""
        file_path = os.path.join(self.storage_path, f"{title}.json")
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None
    
    def save_project(self, title: str, project: Dict) -> None:
        """Save project data."""
        self._save_project(title, project)
    
    def _save_project(self, title: str, project: Dict) -> None:
        """Internal method to save project to file."""
        file_path = os.path.join(self.storage_path, f"{title}.json")
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(project, f, indent=2)
    
    def list_projects(self) -> List[str]:
        """List all available projects."""
        files = os.listdir(self.storage_path)
        return [f[:-5] for f in files if f.endswith('.json')]
    
    def add_draft(self, title: str, draft_content: str) -> None:
        """Add a new draft to the project."""
        project = self.load_project(title)
        if project:
            project['drafts'].append({
                'content': draft_content,
                'created_at': datetime.now().isoformat()
            })
            self.save_project(title, project)
    
    def add_research_progress(self, title: str, progress: str) -> None:
        """Add research progress to the project."""
        project = self.load_project(title)
        if project:
            project['research_progress'].append({
                'content': progress,
                'created_at': datetime.now().isoformat()
            })
            self.save_project(title, project)
    
    def add_citation(self, title: str, citation: str) -> None:
        """Add a citation to the project."""
        project = self.load_project(title)
        if project:
            project['citations'].append(citation)
            self.save_project(title, project)
    
    def add_note(self, title: str, note: str) -> None:
        """Add a note to the project."""
        project = self.load_project(title)
        if project:
            project['notes'].append({
                'content': note,
                'created_at': datetime.now().isoformat()
            })
            self.save_project(title, project)