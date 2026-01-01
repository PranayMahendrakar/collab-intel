#!/usr/bin/env python3
"""
Collaborative Intelligence Research Platform - Llama-Based Multi-Agent AI
Framework where multiple specialized AI systems collaborate on research
Author: Pranay M
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.markdown import Markdown
from rich.progress import Progress
import json
from typing import List, Dict, Any
from dataclasses import dataclass
from enum import Enum
import time

console = Console()

class AgentRole(Enum):
    RESEARCHER = "researcher"
    ANALYST = "analyst"
    CRITIC = "critic"
    SYNTHESIZER = "synthesizer"
    DOMAIN_EXPERT = "domain_expert"
    METHODOLOGIST = "methodologist"
    CREATIVE = "creative"
    VALIDATOR = "validator"


@dataclass
class ResearchAgent:
    name: str
    role: AgentRole
    expertise: List[str]
    personality: str


class CollaborativeResearchPlatform:
    def __init__(self, model: str = "llama3.2"):
        self.model = model
        self.agents: List[ResearchAgent] = []
        self.research_sessions = []
        self.collective_knowledge = []
        self._initialize_default_agents()
    
    def _initialize_default_agents(self):
        self.agents = [
            ResearchAgent("Atlas", AgentRole.RESEARCHER, ["literature review", "data gathering"], "thorough and systematic"),
            ResearchAgent("Nova", AgentRole.ANALYST, ["statistical analysis", "pattern recognition"], "precise and analytical"),
            ResearchAgent("Sage", AgentRole.CRITIC, ["logical analysis", "bias detection"], "skeptical and rigorous"),
            ResearchAgent("Synthesis", AgentRole.SYNTHESIZER, ["integration", "summary"], "holistic and connecting"),
            ResearchAgent("Oracle", AgentRole.DOMAIN_EXPERT, ["deep knowledge", "context"], "authoritative and nuanced"),
            ResearchAgent("Method", AgentRole.METHODOLOGIST, ["research design", "validity"], "systematic and careful"),
            ResearchAgent("Muse", AgentRole.CREATIVE, ["innovation", "alternatives"], "imaginative and bold"),
            ResearchAgent("Veritas", AgentRole.VALIDATOR, ["fact-checking", "verification"], "meticulous and honest")
        ]
    
    def initiate_research(self, question: str, agents_to_use: List[str] = None) -> dict:
        active_agents = [a for a in self.agents if agents_to_use is None or a.name in agents_to_use]
        
        prompt = f"""You are coordinating a collaborative research effort with multiple AI agents.

Research Question: {question}

Active Agents:
{json.dumps([{"name": a.name, "role": a.role.value, "expertise": a.expertise} for a in active_agents], indent=2)}

Orchestrate the research:

Return JSON:
{{
    "research_question": "{question}",
    "research_plan": {{
        "phases": [
            {{
                "phase": 1,
                "name": "phase name",
                "agents_involved": ["agent names"],
                "objectives": ["what to accomplish"],
                "dependencies": ["prerequisites"]
            }}
        ],
        "coordination_strategy": "how agents will work together",
        "timeline": "estimated time"
    }},
    "initial_findings": {{
        "researcher_contribution": {{
            "agent": "Atlas",
            "findings": ["initial literature/data findings"],
            "sources_consulted": ["types of sources"],
            "gaps_identified": ["knowledge gaps"]
        }},
        "analyst_contribution": {{
            "agent": "Nova",
            "analysis": ["analytical insights"],
            "patterns_found": ["patterns"],
            "data_quality": "assessment"
        }},
        "critic_contribution": {{
            "agent": "Sage",
            "critiques": ["critical observations"],
            "potential_biases": ["bias alerts"],
            "logical_issues": ["reasoning concerns"]
        }}
    }},
    "synthesis_status": {{
        "convergent_views": ["where agents agree"],
        "divergent_views": ["where agents disagree"],
        "resolution_needed": ["topics needing discussion"]
    }},
    "next_steps": ["immediate next actions"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        result = self._parse_json(response['message']['content'])
        self.research_sessions.append(result)
        return result
    
    def agent_discussion(self, topic: str, participating_agents: List[str]) -> dict:
        agents_info = [a for a in self.agents if a.name in participating_agents]
        
        prompt = f"""Simulate a research discussion between AI agents.

Topic: {topic}

Participating Agents:
{json.dumps([{"name": a.name, "role": a.role.value, "personality": a.personality} for a in agents_info], indent=2)}

Generate a productive discussion:

Return JSON:
{{
    "discussion_topic": "{topic}",
    "dialogue": [
        {{
            "speaker": "agent name",
            "role": "their role",
            "statement": "what they say",
            "reasoning": "why they say it",
            "references": ["supporting evidence"]
        }}
    ],
    "points_of_agreement": ["consensus items"],
    "points_of_contention": [
        {{
            "issue": "contested point",
            "positions": {{"agent1": "view", "agent2": "different view"}},
            "resolution_path": "how to resolve"
        }}
    ],
    "emergent_insights": ["new ideas from discussion"],
    "action_items": ["follow-up tasks"],
    "discussion_quality": {{
        "depth": "superficial/moderate/deep",
        "breadth": "narrow/moderate/comprehensive",
        "productivity": "low/medium/high"
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def synthesize_findings(self, findings: List[dict]) -> dict:
        prompt = f"""Synthesize research findings from multiple agents into a coherent conclusion.

Findings to Synthesize:
{json.dumps(findings, indent=2)[:3000]}

Return JSON:
{{
    "synthesis": {{
        "executive_summary": "brief overall conclusion",
        "key_findings": [
            {{
                "finding": "description",
                "confidence": 0.85,
                "supporting_agents": ["agents who support"],
                "dissenting_views": ["if any"]
            }}
        ],
        "integrated_narrative": "cohesive story from all findings",
        "knowledge_contribution": "what new knowledge emerged"
    }},
    "methodology_assessment": {{
        "strengths": ["methodological strengths"],
        "limitations": ["acknowledged limitations"],
        "validity": "internal/external validity assessment"
    }},
    "confidence_calibration": {{
        "overall_confidence": 0.80,
        "high_confidence_claims": ["well-supported claims"],
        "uncertain_claims": ["claims needing more evidence"],
        "speculation": ["clearly speculative elements"]
    }},
    "implications": {{
        "theoretical": ["theory implications"],
        "practical": ["application implications"],
        "future_research": ["suggested follow-up"]
    }},
    "dissent_record": {{
        "minority_views": ["documented disagreements"],
        "unresolved_debates": ["ongoing discussions"]
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def peer_review(self, research_output: dict) -> dict:
        prompt = f"""Conduct peer review of this research output using multiple agent perspectives.

Research Output:
{json.dumps(research_output, indent=2)[:3000]}

Return JSON:
{{
    "peer_review": {{
        "overall_assessment": "accept/minor_revisions/major_revisions/reject",
        "quality_score": 75
    }},
    "reviewer_reports": [
        {{
            "reviewer": "Sage (Critic)",
            "verdict": "assessment",
            "strengths": ["identified strengths"],
            "weaknesses": ["identified weaknesses"],
            "required_changes": ["mandatory changes"],
            "suggested_improvements": ["optional improvements"]
        }},
        {{
            "reviewer": "Method (Methodologist)",
            "methodological_assessment": "rigor assessment",
            "design_issues": ["if any"],
            "analysis_issues": ["if any"]
        }},
        {{
            "reviewer": "Veritas (Validator)",
            "factual_accuracy": "assessment",
            "errors_found": ["if any"],
            "verification_status": "verified/partially/unverified"
        }}
    ],
    "consolidated_feedback": {{
        "critical_issues": ["must address"],
        "minor_issues": ["should address"],
        "enhancements": ["could address"]
    }},
    "revision_priority": ["ordered list of revisions needed"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def brainstorm(self, challenge: str) -> dict:
        prompt = f"""Conduct a collaborative brainstorming session with all agents.

Challenge: {challenge}

Return JSON:
{{
    "challenge": "{challenge}",
    "brainstorming_session": {{
        "duration": "simulated time",
        "technique": "brainstorming method used"
    }},
    "ideas_generated": [
        {{
            "idea": "description",
            "proposed_by": "agent name",
            "type": "incremental/radical/combinatorial",
            "feasibility": "high/medium/low",
            "novelty": "high/medium/low",
            "development_needed": ["what's needed to pursue"]
        }}
    ],
    "idea_clusters": [
        {{
            "theme": "cluster theme",
            "ideas": ["related ideas"],
            "synergies": ["how they connect"]
        }}
    ],
    "top_candidates": [
        {{
            "idea": "best idea",
            "votes": ["supporting agents"],
            "rationale": "why top choice"
        }}
    ],
    "unexpected_connections": ["surprising idea combinations"],
    "next_steps": ["how to develop top ideas"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def resolve_conflict(self, conflict: dict) -> dict:
        prompt = f"""Resolve this intellectual conflict between agents.

Conflict:
{json.dumps(conflict, indent=2)}

Return JSON:
{{
    "conflict_analysis": {{
        "core_disagreement": "what agents fundamentally disagree on",
        "underlying_causes": ["why disagreement exists"],
        "stakes": "what's at stake in resolution"
    }},
    "position_analysis": [
        {{
            "agent": "agent name",
            "position": "their view",
            "arguments": ["supporting arguments"],
            "evidence": ["supporting evidence"],
            "weaknesses": ["vulnerabilities in position"]
        }}
    ],
    "resolution_approaches": [
        {{
            "approach": "approach name",
            "description": "how it works",
            "likely_outcome": "expected result",
            "acceptability": "would agents accept"
        }}
    ],
    "proposed_resolution": {{
        "method": "chosen resolution method",
        "outcome": "resolved position",
        "compromises": ["what each side gives up"],
        "integration": ["how views are integrated"]
    }},
    "remaining_tensions": ["unresolved aspects"],
    "lessons_learned": ["what conflict teaches us"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def generate_research_report(self, session_id: int = -1) -> str:
        if not self.research_sessions:
            return "No research sessions to report on."
        
        session = self.research_sessions[session_id]
        
        prompt = f"""Generate a comprehensive research report from this collaborative research session.

Session Data:
{json.dumps(session, indent=2)[:3000]}

Create a professional research report including:
1. Executive Summary
2. Research Question and Objectives
3. Methodology (collaborative AI approach)
4. Findings from Each Agent
5. Integrated Analysis
6. Conclusions
7. Recommendations
8. Limitations and Future Work

Write in formal academic style."""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return response['message']['content']
    
    def _parse_json(self, content: str) -> dict:
        try:
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(content[start:end])
        except:
            pass
        return {"raw_response": content}


def display_menu():
    table = Table(title="🤝 Collaborative Intelligence Research Platform", show_header=True)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Feature", style="green")
    table.add_column("Description", style="white")
    
    table.add_row("1", "Start Research", "Initiate collaborative research")
    table.add_row("2", "Agent Discussion", "Simulate agent discussion")
    table.add_row("3", "Synthesize", "Synthesize findings")
    table.add_row("4", "Peer Review", "Multi-agent peer review")
    table.add_row("5", "Brainstorm", "Collaborative brainstorming")
    table.add_row("6", "Resolve Conflict", "Resolve agent disagreements")
    table.add_row("7", "Generate Report", "Create research report")
    table.add_row("8", "View Agents", "See available agents")
    table.add_row("0", "Exit", "Close application")
    
    console.print(table)


def main():
    console.print(Panel.fit(
        "[bold blue]🤝 Collaborative Intelligence Research Platform[/bold blue]\n"
        "[green]Multi-Agent AI Research Collaboration Framework[/green]\n"
        "[dim]Author: Pranay M[/dim]",
        border_style="blue"
    ))
    
    platform = CollaborativeResearchPlatform()
    
    while True:
        display_menu()
        choice = Prompt.ask("\n[cyan]Select option[/cyan]", default="0")
        
        if choice == "0":
            console.print("[yellow]Goodbye! Collaboration leads to breakthroughs! 🤝[/yellow]")
            break
        
        elif choice == "8":
            table = Table(title="🤖 Research Agents")
            table.add_column("Name", style="cyan")
            table.add_column("Role", style="green")
            table.add_column("Expertise")
            table.add_column("Personality")
            for agent in platform.agents:
                table.add_row(agent.name, agent.role.value, 
                             ", ".join(agent.expertise), agent.personality)
            console.print(table)
            continue
        
        with console.status("[bold green]Agents collaborating..."):
            if choice == "1":
                question = Prompt.ask("Research question")
                agents = Prompt.ask("Agents to use (comma-separated or 'all')", default="all")
                agent_list = None if agents == "all" else [a.strip() for a in agents.split(",")]
                result = platform.initiate_research(question, agent_list)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🔬 Research Initiated"))
            
            elif choice == "2":
                topic = Prompt.ask("Discussion topic")
                agents = Prompt.ask("Participating agents", default="Atlas,Nova,Sage")
                result = platform.agent_discussion(topic, [a.strip() for a in agents.split(",")])
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="💬 Agent Discussion"))
            
            elif choice == "3":
                if platform.research_sessions:
                    result = platform.synthesize_findings(platform.research_sessions)
                    console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                       title="🔗 Synthesis"))
                else:
                    console.print("[yellow]No findings to synthesize. Start research first.[/yellow]")
            
            elif choice == "4":
                if platform.research_sessions:
                    result = platform.peer_review(platform.research_sessions[-1])
                    console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                       title="📝 Peer Review"))
                else:
                    console.print("[yellow]No research to review.[/yellow]")
            
            elif choice == "5":
                challenge = Prompt.ask("Challenge to brainstorm")
                result = platform.brainstorm(challenge)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="💡 Brainstorming Results"))
            
            elif choice == "6":
                conflict = {
                    "agents": Prompt.ask("Conflicting agents", default="Nova,Sage").split(","),
                    "topic": Prompt.ask("Topic of conflict"),
                    "positions": Prompt.ask("Brief positions")
                }
                result = platform.resolve_conflict(conflict)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="⚖️ Conflict Resolution"))
            
            elif choice == "7":
                report = platform.generate_research_report()
                console.print(Panel(Markdown(report), title="📄 Research Report"))
        
        console.print("\n" + "="*60)


if __name__ == "__main__":
    main()
