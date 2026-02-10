#!/usr/bin/env python3
"""
RoleColorAI Resume Analyzer
A lightweight NLP prototype that analyzes resumes through a team-role lens.
"""

import re
from typing import Dict, List, Tuple
from collections import Counter
import math


class RoleColorAnalyzer:
    """
    Main class for analyzing resumes and identifying RoleColor traits.
    """
    
    def __init__(self):
        """Initialize the RoleColor keyword framework."""
        self.role_colors = {
            'Builder': {
                'keywords': [
                    'strategy', 'strategic', 'vision', 'innovate', 'innovation', 'architecture',
                    'design', 'build', 'create', 'develop', 'lead', 'pioneer', 'founder',
                    'scalable', 'framework', 'blueprint', 'roadmap', 'long-term', 'growth',
                    'transform', 'transformation', 'revolutionize', 'breakthrough', 'invent',
                    'prototype', 'conceptualize', 'architect', 'engineer', 'system', 'platform'
                ],
                'weight': 1.0,
                'description': 'Drives innovation, vision, and strategy'
            },
            'Enabler': {
                'keywords': [
                    'collaborate', 'collaboration', 'coordinate', 'coordination', 'cross-functional',
                    'teamwork', 'partner', 'partnership', 'facilitate', 'enable', 'empower',
                    'bridge', 'connect', 'liaise', 'communicate', 'communication', 'stakeholder',
                    'relationship', 'network', 'alliance', 'synergy', 'cooperation', 'integration',
                    'unify', 'consensus', 'mediate', 'negotiate', 'influence', 'persuade'
                ],
                'weight': 1.0,
                'description': 'Connects people, executes plans, and bridges gaps'
            },
            'Thriver': {
                'keywords': [
                    'fast-paced', 'deadline', 'deadlines', 'ownership', 'accountable', 'accountability',
                    'adapt', 'adaptable', 'flexible', 'agile', 'quick', 'rapid', 'urgent', 'pressure',
                    'deliver', 'delivery', 'execute', 'execution', 'perform', 'performance',
                    'results-driven', 'outcome', 'impact', 'efficient', 'productive', 'hustle',
                    'grind', 'pivot', 'scale', 'accelerate', 'optimize', 'win', 'compete'
                ],
                'weight': 1.0,
                'description': 'Performs under pressure and adapts quickly'
            },
            'Supportee': {
                'keywords': [
                    'reliable', 'reliability', 'consistent', 'consistency', 'maintain', 'maintenance',
                    'stable', 'stability', 'document', 'documentation', 'support', 'help', 'assist',
                    'quality', 'standards', 'process', 'procedure', 'guideline', 'protocol',
                    'monitor', 'monitoring', 'oversight', 'compliance', 'thorough', 'detailed',
                    'meticulous', 'precise', 'accurate', 'dependable', 'trustworthy', 'steady'
                ],
                'weight': 1.0,
                'description': 'Ensures reliability, consistency, and stability'
            }
        }
        
        # Compile regex patterns for efficient matching
        self._compile_patterns()
    
    def _compile_patterns(self):
        """Pre-compile regex patterns for each role color."""
        for role, data in self.role_colors.items():
            # Create case-insensitive word boundaries for each keyword
            patterns = []
            for keyword in data['keywords']:
                # Use word boundaries to avoid partial matches
                pattern = r'\b' + re.escape(keyword) + r'\b'
                patterns.append(pattern)
            data['compiled_patterns'] = [re.compile(pattern, re.IGNORECASE) for pattern in patterns]
    
    def preprocess_text(self, text: str) -> str:
        """
        Clean and preprocess the resume text.
        
        Args:
            text: Raw resume text
            
        Returns:
            Cleaned text
        """
        # Convert to lowercase
        text = text.lower()
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s\.\,\!\?\-]', ' ', text)
        return text.strip()
    
    def count_keyword_matches(self, text: str, role: str) -> int:
        """
        Count keyword matches for a specific role color.
        
        Args:
            text: Preprocessed text
            role: Role color name
            
        Returns:
            Number of keyword matches
        """
        if role not in self.role_colors:
            return 0
        
        count = 0
        for pattern in self.role_colors[role]['compiled_patterns']:
            matches = pattern.findall(text)
            count += len(matches)
        
        return count
    
    def calculate_scores(self, text: str) -> Dict[str, float]:
        """
        Calculate RoleColor scores for the given text.
        
        Args:
            text: Resume text
            
        Returns:
            Dictionary with normalized scores for each role color
        """
        # Preprocess text
        clean_text = self.preprocess_text(text)
        
        # Count keyword matches for each role
        raw_scores = {}
        for role in self.role_colors:
            count = self.count_keyword_matches(clean_text, role)
            # Apply weight and normalize by text length
            word_count = len(clean_text.split())
            if word_count > 0:
                raw_scores[role] = (count * self.role_colors[role]['weight']) / math.sqrt(word_count)
            else:
                raw_scores[role] = 0
        
        # Normalize scores to sum to 1
        total_score = sum(raw_scores.values())
        if total_score > 0:
            normalized_scores = {role: score/total_score for role, score in raw_scores.items()}
        else:
            # If no matches, assign equal scores
            normalized_scores = {role: 0.25 for role in self.role_colors}
        
        return normalized_scores
    
    def get_dominant_role(self, scores: Dict[str, float]) -> Tuple[str, float]:
        """
        Identify the dominant RoleColor from scores.
        
        Args:
            scores: Normalized role color scores
            
        Returns:
            Tuple of (dominant_role, dominant_score)
        """
        dominant_role = max(scores, key=scores.get)
        return dominant_role, scores[dominant_role]
    
    def generate_summary_rewrite(self, original_summary: str, dominant_role: str) -> str:
        """
        Generate a rewritten summary aligned to the dominant RoleColor.
        
        Args:
            original_summary: Original resume summary
            dominant_role: The dominant RoleColor
            
        Returns:
            Rewritten summary
        """
        # Template-based approach for each role
        templates = {
            'Builder': [
                "Strategic {role} with a strong focus on {focus1}, {focus2}, and long-term vision. "
                "Proven ability to design solutions that drive innovation and support scalable growth.",
                
                "Visionary {role} specializing in {focus1} and {focus2}. "
                "Expert in building frameworks that enable organizational transformation and breakthrough results.",
                
                "Innovative {role} with expertise in {focus1} and {focus2}. "
                "Skilled in architecting solutions that create competitive advantage and market leadership."
            ],
            'Enabler': [
                "Collaborative {role} skilled in {focus1} and {focus2}. "
                "Expert at building partnerships and facilitating cross-functional teamwork to achieve shared goals.",
                
                "Relationship-focused {role} with expertise in {focus1} and {focus2}. "
                "Proven ability to bridge gaps between teams and stakeholders to drive collective success.",
                
                "Connective {role} specializing in {focus1} and {focus2}. "
                "Skilled at creating synergy through effective communication and strategic partnership building."
            ],
            'Thriver': [
                "Results-driven {role} excelling in {focus1} and {focus2}. "
                "Demonstrated ability to deliver under pressure and adapt quickly to changing priorities.",
                
                "High-impact {role} with expertise in {focus1} and {focus2}. "
                "Proven track record of executing efficiently and driving measurable outcomes in fast-paced environments.",
                
                "Dynamic {role} specializing in {focus1} and {focus2}. "
                "Expert at taking ownership and delivering results while maintaining flexibility under tight deadlines."
            ],
            'Supportee': [
                "Reliable {role} with expertise in {focus1} and {focus2}. "
                "Committed to maintaining high standards and ensuring consistent, quality outcomes.",
                
                "Detail-oriented {role} skilled in {focus1} and {focus2}. "
                "Focused on creating stable processes and documentation that ensure long-term operational excellence.",
                
                "Dependable {role} specializing in {focus1} and {focus2}. "
                "Expert at maintaining quality standards and providing thorough support for team success."
            ]
        }
        
        # Extract key information from original summary
        role_keywords = self._extract_role_keywords(original_summary)
        focus_areas = self._extract_focus_areas(original_summary)
        
        # Select template and fill in
        role_templates = templates.get(dominant_role, templates['Supportee'])
        template = role_templates[len(original_summary) % len(role_templates)]  # Simple selection
        
        # Fill template
        role = role_keywords if role_keywords else "professional"
        focus1 = focus_areas[0] if len(focus_areas) > 0 else "strategic initiatives"
        focus2 = focus_areas[1] if len(focus_areas) > 1 else "operational excellence"
        
        rewritten = template.format(role=role, focus1=focus1, focus2=focus2)
        
        return rewritten
    
    def _extract_role_keywords(self, text: str) -> str:
        """Extract role/profession keywords from summary."""
        common_roles = [
            'engineer', 'developer', 'manager', 'analyst', 'designer', 'consultant',
            'specialist', 'coordinator', 'administrator', 'director', 'lead'
        ]
        
        text_lower = text.lower()
        for role in common_roles:
            if role in text_lower:
                return role
        
        return ""
    
    def _extract_focus_areas(self, text: str) -> List[str]:
        """Extract focus areas from summary."""
        # Simple keyword extraction for focus areas
        technical_terms = [
            'software development', 'backend', 'frontend', 'data analysis', 'project management',
            'system design', 'api development', 'database management', 'cloud computing',
            'machine learning', 'devops', 'quality assurance', 'user experience', 'product development'
        ]
        
        text_lower = text.lower()
        found_areas = []
        
        for term in technical_terms:
            if term in text_lower:
                found_areas.append(term)
        
        return found_areas[:2]  # Return top 2
    
    def analyze_resume(self, resume_text: str, summary: str = None) -> Dict:
        """
        Complete analysis of a resume.
        
        Args:
            resume_text: Full resume text
            summary: Optional summary section (if not provided, will try to extract)
            
        Returns:
            Complete analysis results
        """
        # Calculate scores
        scores = self.calculate_scores(resume_text)
        dominant_role, dominant_score = self.get_dominant_role(scores)
        
        # Handle summary
        if summary is None:
            # Try to extract first few lines as summary
            lines = resume_text.strip().split('\n')
            summary = ' '.join(lines[:3]) if lines else ""
        
        # Generate rewritten summary
        rewritten_summary = self.generate_summary_rewrite(summary, dominant_role)
        
        return {
            'scores': scores,
            'dominant_role': dominant_role,
            'dominant_score': dominant_score,
            'original_summary': summary,
            'rewritten_summary': rewritten_summary
        }


def main():
    """Example usage of the RoleColor analyzer."""
    analyzer = RoleColorAnalyzer()
    
    # Sample resume text
    sample_resume = """
    Software engineer with 5 years of experience in backend development and APIs.
    Led the design and implementation of scalable microservices architecture.
    Collaborated with cross-functional teams to deliver innovative solutions.
    Documented processes and maintained high code quality standards.
    """
    
    # Analyze the resume
    results = analyzer.analyze_resume(sample_resume)
    
    # Print results
    print("=== RoleColor Analysis Results ===")
    print("\nScore Distribution:")
    for role, score in results['scores'].items():
        print(f"{role}: {score:.2f}")
    
    print(f"\nDominant Role: {results['dominant_role']} ({results['dominant_score']:.2f})")
    print(f"\nOriginal Summary: {results['original_summary']}")
    print(f"\nRewritten Summary: {results['rewritten_summary']}")


if __name__ == "__main__":
    main()
