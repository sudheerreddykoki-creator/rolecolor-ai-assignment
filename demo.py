#!/usr/bin/env python3
"""
Demo script showcasing RoleColorAI analysis on different resume types.
"""

from rolecolor_analyzer import RoleColorAnalyzer
import os


def load_resume_sample(filename):
    """Load resume sample from file."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read().strip()
    except FileNotFoundError:
        print(f"Error: Could not find file {filename}")
        return None


def analyze_and_print(analyzer, resume_text, title):
    """Analyze resume and print formatted results."""
    print(f"\n{'='*60}")
    print(f"📋 {title}")
    print(f"{'='*60}")
    
    results = analyzer.analyze_resume(resume_text)
    
    print("\n📊 Score Distribution:")
    for role, score in results['scores'].items():
        bar = "█" * int(score * 20)  # Simple bar chart
        print(f"  {role:10} : {score:.2f} {bar}")
    
    print(f"\n🎯 Dominant Role: {results['dominant_role']} ({results['dominant_score']:.2f})")
    
    print(f"\n📝 Original Summary:")
    print(f"  {results['original_summary']}")
    
    print(f"\n✨ Rewritten Summary:")
    print(f"  {results['rewritten_summary']}")


def main():
    """Run demo on all sample resumes."""
    analyzer = RoleColorAnalyzer()
    
    print("🚀 RoleColorAI Resume Analyzer Demo")
    print("Analyzing different resume types to demonstrate RoleColor detection...")
    
    # Sample resumes to analyze
    samples = [
        ("sample_resumes/builder_resume.txt", "Builder-Dominant Resume"),
        ("sample_resumes/enabler_resume.txt", "Enabler-Dominant Resume"),
        ("sample_resumes/thriver_resume.txt", "Thriver-Dominant Resume"),
        ("sample_resumes/supportee_resume.txt", "Supportee-Dominant Resume")
    ]
    
    for filename, title in samples:
        resume_text = load_resume_sample(filename)
        if resume_text:
            analyze_and_print(analyzer, resume_text, title)
    
    print(f"\n{'='*60}")
    print("✅ Demo Complete!")
    print("Each resume shows how different RoleColor traits are detected and emphasized.")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
