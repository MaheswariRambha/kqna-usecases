"""
NLP Query Helper - Translates natural language to Cypher and results to English
Uses Google Vertex AI (Gemini) via Application Default Credentials (ADC).
Copied from neo4j/nlp_helper.py to remove dependency on neo4j folder
"""

import logging
import os
import json
from typing import Dict, Any, List
from dotenv import load_dotenv
import vertexai
from vertexai.generative_models import GenerativeModel, GenerationConfig

load_dotenv()
logger = logging.getLogger(__name__)

# Google Cloud Configuration
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")

class NLPQueryHelper:
    """Helper class to translate natural language questions to Cypher and results to English"""
    
    def __init__(self, neo4j_conn):
        self.neo4j_conn = neo4j_conn
        self.project_id = PROJECT_ID
        self.location = LOCATION
        self.model = None
        
        # Initialize Vertex AI using Application Default Credentials (ADC)
        if self.project_id:
            try:
                vertexai.init(project=self.project_id, location=self.location)
                self.model = GenerativeModel("gemini-2.5-flash") 
                self.generation_config = GenerationConfig(
                    temperature=0.1,
                    top_p=0.8,
                    top_k=40,
                    max_output_tokens=2048,
                )
                logger.info(f"Vertex AI initialized successfully (Project: {self.project_id})")
            except Exception as e:
                logger.error(f"Vertex AI Initialization Failed: {str(e)}")
                logger.warning("NLP features will degrade to Pattern-Matching mode.")
                self.model = None
        else:
            logger.warning("GCP_PROJECT_ID not found. Using pattern-based fallback.")

    def generate_content(self, prompt: str) -> str:
        """Wrapper to call Gemini with error handling"""
        if not self.model:
            raise Exception("Model not initialized")
        response = self.model.generate_content(prompt, generation_config=self.generation_config)
        return response.text

    def get_schema_context(self) -> str:
        """Get detailed schema information from Neo4j"""
        try:
            schema_parts = []
            labels_query = """
            CALL db.labels() YIELD label
            CALL {
                WITH label
                MATCH (n)
                WHERE label IN labels(n)
                RETURN count(n) as nodeCount LIMIT 1
            }
            RETURN label, nodeCount
            ORDER BY nodeCount DESC LIMIT 15
            """
            labels_result = self.neo4j_conn.execute_query(labels_query)
            schema_parts.append("=== NODES ===")
            for record in labels_result:
                schema_parts.append(f"Label: {record['label']} (Count: {record['nodeCount']})")
            
            rels_query = "CALL db.relationshipTypes() YIELD relationshipType RETURN relationshipType LIMIT 15"
            rels_result = self.neo4j_conn.execute_query(rels_query)
            schema_parts.append("\n=== RELATIONSHIPS ===")
            rels = [r['relationshipType'] for r in rels_result]
            schema_parts.append(", ".join(rels))
            return "\n".join(schema_parts)
        except Exception as e:
            logger.error(f"Error getting schema: {str(e)}")
            return "Schema unavailable"

    def get_sample_data(self) -> Dict[str, List[Dict]]:
        """Get sample data for context"""
        try:
            samples = {}
            labels_query = "CALL db.labels() YIELD label RETURN label LIMIT 5"
            labels = self.neo4j_conn.execute_query(labels_query)
            for label_record in labels:
                label = label_record["label"]
                sample_query = f"MATCH (n:`{label}`) RETURN properties(n) as props LIMIT 1"
                sample_result = self.neo4j_conn.execute_query(sample_query)
                samples[label] = [r["props"] for r in sample_result]
            return samples
        except Exception:
            return {}

    def _format_sample_data(self, sample_data: Dict[str, List[Dict]]) -> str:
        if not sample_data: return ""
        formatted = []
        for label, samples in sample_data.items():
            for sample in samples:
                clean = {k: v for k, v in sample.items() if k not in ['uri', 'sourceFile']}
                formatted.append(f"{label}: {clean}")
        return "\n".join(formatted)

    def generate_cypher_query(self, question: str) -> Dict[str, Any]:
        """Convert natural language to Cypher using Vertex AI or Fallback"""
        if self.model:
            try:
                schema = self.get_schema_context()
                sample_data = self.get_sample_data()
                prompt = f"""You are a Neo4j Cypher expert specializing in ontology and knowledge graph queries.

=== DATABASE SCHEMA ===
{schema}

=== SAMPLE DATA ===
{self._format_sample_data(sample_data)}

=== ONTOLOGY STRUCTURE GUIDE ===
This is an ontology/knowledge graph with the following patterns:
- Classes/Concepts: Nodes with label="Class" and property "name"
- Properties: Nodes with labels like "ObjectProperty" or "DatatypeProperty"
- Relationships: SUBCLASS_OF, HAS_DOMAIN, HAS_RANGE, RELATED, etc.
- Definitions: Many nodes have a "comment" or "description" property
- Labels: Nodes may have "label" property for human-readable names

=== QUERY PATTERNS ===
For "Define X" or "What is X" or "Explain X":
- Search for nodes where name contains X (case-insensitive)
- Return: name, label, comment, description, type, and related properties
- Example: MATCH (n) WHERE toLower(n.name) CONTAINS toLower("customer") OR toLower(n.label) CONTAINS toLower("customer") RETURN n.name as name, n.label as label, n.comment as comment, n.description as description, n.type as type LIMIT 10

For "List all X" or "Show X":
- Match nodes by type or name pattern

For "How are X and Y related":
- Find paths between nodes

For "Properties of X":
- Find properties related to a class

=== USER QUESTION ===
{question}

=== INSTRUCTIONS ===
1. Analyze the question to understand the user's intent
2. Generate a Cypher query that will provide meaningful, relevant results
3. For definition queries, search by name OR label (case-insensitive) and return descriptive properties
4. Use LIMIT to keep results manageable (10-25 for definitions, up to 100 for listings)
5. Return all relevant properties that would help answer the question

Return ONLY valid JSON in this exact format (no markdown, no code blocks):
{{
    "cypher_query": "MATCH ... WHERE ... RETURN ... LIMIT ...",
    "description": "Brief explanation of what this query does"
}}"""
                response = self.generate_content(prompt)
                json_str = response.strip().replace('```json', '').replace('```', '').strip()
                return json.loads(json_str)
            except Exception as e:
                logger.warning(f"AI translation failed, switching to fallback. Error: {str(e)}")
        return self._fallback_cypher_generation(question)

    def _fallback_cypher_generation(self, question: str) -> Dict[str, Any]:
        """Simple regex-based fallback if AI fails"""
        q = question.lower()
        words = question.split()
        search_terms = [w for w in words if w.lower() not in ['define', 'what', 'is', 'explain', 'about', 'the', 'a', 'an', 'tell', 'me']]
        search_term = ' '.join(search_terms) if search_terms else ''
        
        if any(keyword in q for keyword in ["define", "what is", "explain", "tell me about"]):
            if search_term:
                cypher = f"""MATCH (n) 
WHERE toLower(n.name) CONTAINS toLower("{search_term}") 
   OR toLower(n.label) CONTAINS toLower("{search_term}")
RETURN n.name as name, n.label as label, n.comment as comment, 
       n.description as description, n.type as type, labels(n) as labels 
LIMIT 10"""
                desc = f"Searching for definitions of '{search_term}'"
            else:
                cypher = "MATCH (n:Class) RETURN n.name, n.label, n.comment LIMIT 10"
                desc = "Listing available classes"
        elif "count" in q or "how many" in q:
            cypher = "MATCH (n) RETURN count(n) as total_nodes"
            desc = "Counting nodes"
        elif "list" in q or "show" in q:
            cypher = "MATCH (n:Class) RETURN n.name as name, n.label as label LIMIT 25" if "class" in q else "MATCH (n) RETURN n.name as name, n.label as label, labels(n) as type LIMIT 25"
            desc = "Listing nodes"
        else:
            cypher = "MATCH (n) RETURN n.name, n.label, labels(n) LIMIT 10"
            desc = "General search"
            
        return {"cypher_query": cypher, "description": desc, "is_fallback": True}

    def generate_natural_response(self, question: str, results: List[Dict], cypher: str) -> str:
        """Generate English response using Vertex AI or Fallback"""
        if self.model:
            try:
                count = len(results)
                data_preview = json.dumps(results[:5], default=str, indent=2)
                prompt = f"""You are a knowledgeable assistant explaining ontology/knowledge graph data to users.

=== USER QUESTION ===
{question}

=== QUERY RESULTS ({count} total) ===
{data_preview}

=== INSTRUCTIONS ===
1. Provide a clear, helpful answer based on the data provided
2. For list questions: Format the response with bullet points (using "- " prefix for each item)
3. For definition questions: Start with the name/label, include the definition from "comment" or "description" field if available
4. Be conversational but precise
5. Use actual values from the results
6. Format your response with Markdown for better readability:
   - Use bullet lists (- item) for listing multiple items
   - Use **bold** for emphasis
   - Use numbered lists (1. item) when showing steps or ordered items
   - Add line breaks between sections
7. Return properly formatted Markdown text

Answer:"""
                return self.generate_content(prompt).strip()
            except Exception as e:
                logger.warning(f"AI response generation failed: {str(e)}")
        
        count = len(results)
        if count == 0:
            return "No results found."
        return self._format_result_as_markdown(results, count)
    
    def _format_result_as_markdown(self, results: List[Dict], count: int) -> str:
        """Format results as markdown for better UI rendering"""
        if not results:
            return "No results found."
        
        # Check if all results have a single field (like a list query)
        first_result = results[0]
        if len(first_result) == 1:
            key = list(first_result.keys())[0]
            values = [r[key] for r in results if key in r]
            
            # If it's a simple list, format as bullet points
            if all(isinstance(v, (str, int, float)) for v in values):
                lines = [f"I found **{count}** result{'s' if count != 1 else ''}:\n"]
                for value in values:
                    lines.append(f"- {value}")
                return "\n".join(lines)
        
        # For complex results, format the first result with details
        lines = [f"I found **{count}** result{'s' if count != 1 else ''}.\n"]
        lines.append("**First result details:**\n")
        
        data = first_result
        for key, value in data.items():
            if isinstance(value, bool):
                value_str = "Yes" if value else "No"
            elif value is None or value == "":
                continue
            else:
                value_str = str(value)
            key_readable = key.replace('_', ' ').capitalize()
            lines.append(f"- **{key_readable}**: {value_str}")
        
        return "\n".join(lines)

    def query(self, question: str) -> Dict[str, Any]:
        """Main execution flow"""
        try:
            generated = self.generate_cypher_query(question)
            cypher = generated.get("cypher_query")
            results = self.neo4j_conn.execute_query(cypher)
            answer = self.generate_natural_response(question, results, cypher)
            return {
                "question": question,
                "answer": answer,
                "cypher_query": cypher,
                "results": results[:50],
                "result_count": len(results),
                "status": "success"
            }
        except Exception as e:
            logger.error(f"Fatal Query Error: {str(e)}")
            return {
                "question": question,
                "answer": "I'm sorry, I couldn't process that request due to a system error.",
                "cypher_query": "",
                "results": [],
                "result_count": 0,
                "status": "error",
                "error_details": str(e)
            }
