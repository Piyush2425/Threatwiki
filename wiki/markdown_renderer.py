from datetime import datetime
from ingestion.planner.plan_schema import PublicRecord

class MarkdownRenderer:
    """Safely renders PublicRecord data into markdown, strictly avoiding internal reasonings."""
    
    @staticmethod
    def render_actor(record: PublicRecord) -> str:
        lines = [
            f"# {record.title}",
            "",
        ]
        
        # Meta Info
        aliases = ", ".join(record.aliases) if record.aliases else "None"
        country = ", ".join(record.country) if record.country else "Unknown"
        motivation = ", ".join(record.motivation) if record.motivation else "Unknown"
        
        lines.extend([
            f"> **Also known as:** {aliases}",
            f"> **Country:** {country} | **Motivation:** {motivation}",
            "",
            "---",
            "",
            "## Summary",
            record.summary,
            "",
            "## Overview",
            record.overview,
            ""
        ])
        
        # Techniques
        lines.append("## Tactics, Techniques & Procedures")
        if record.techniques:
            for t in record.techniques:
                lines.append(f"- **{t.get('id', 'Unknown')}** ({t.get('tactic', 'Unknown')}): {t.get('name', '')} - {t.get('description', '')}")
        else:
            lines.append("No techniques publicly documented.")
        lines.append("")
            
        # Tools
        lines.append("## Tools & Malware")
        if record.tools:
            for t in record.tools:
                lines.append(f"- **{t.get('name', 'Unknown')}** ({t.get('type', 'Unknown')}): {t.get('description', '')}")
        else:
            lines.append("No tools or malware publicly documented.")
        lines.append("")
        
        # Operations
        lines.append("## Operations")
        if record.operations:
            for o in record.operations:
                lines.append(f"- **{o.get('date', 'Unknown')}**: {o.get('activity', '')}")
        else:
            lines.append("No specific operations described in sources.")
        lines.append("")

        # References
        lines.append("## References")
        if record.references:
            for idx, r in enumerate(record.references, 1):
                lines.append(f"[{idx}] {r.get('title', r.get('source', 'Link'))} — {r.get('url', '')} (Source: {r.get('source', '')})")
        else:
            lines.append("No references available.")
        
        timestamp = datetime.utcnow().isoformat()
        lines.extend([
            "",
            "---",
            f"*Generated securely by ThreatWiki on {timestamp}*",
            f"*(Internal processing metrics hidden)*",
        ])
        
        return "\n".join(lines)
