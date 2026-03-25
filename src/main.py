import os
from typing import Dict, List
from pathlib import Path
from transformers import CodeAnalysisModel
from git import Repo

class GitQualityAI:
    def __init__(self, repo_path: str):
        self.repo = Repo(repo_path)
        self.model = CodeAnalysisModel.from_pretrained('gitquality/code-analyzer-v1')
        self.config = self._load_config()
    
    def analyze_diff(self, commit_sha: str) -> Dict[str, List[str]]:
        """Analyze code changes in a specific commit"""
        diff = self.repo.commit(commit_sha).diff()
        results = {}
        
        for change in diff:
            analysis = self.model.analyze_change(
                before=change.a_blob.data_stream.read().decode('utf-8'),
                after=change.b_blob.data_stream.read().decode('utf-8')
            )
            results[change.b_path] = analysis
        
        return results
    
    def _load_config(self) -> Dict:
        config_path = Path('.gitquality.yml')
        if not config_path.exists():
            return self._create_default_config()
        return yaml.safe_load(config_path.read_text())

if __name__ == '__main__':
    analyzer = GitQualityAI('.')
    results = analyzer.analyze_diff('HEAD')
    print(results)