# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Business Semantics Generator V2 Agent.

This agent analyzes data relationship ontologies (TTL) and information schemas (JSON)
to provide a comprehensive understanding of the business semantics. It focuses on
the "What" and "Why" - explaining business concepts, rules, and purpose rather than
technical implementation details.

The business semantic layer sits on top of the data relationship ontology and provides:
- Business concept identification (Customer, Vehicle, Warranty Claim, Manufacturing Plant)
- Technology-agnostic business rules
- A stable, human-readable map of the business
"""

from google.adk.agents import Agent, SequentialAgent

from .tools import (
    # File-based loading
    load_json_schema,
    load_ttl_ontology,
    # Content-based parsing
    parse_json_schema_content,
    parse_ttl_content,
    # Analysis tools
    get_all_classes,
    get_all_properties,
    get_ontology_namespaces,
    get_class_details,
    get_entities_by_domain,
    get_business_concepts,
    get_business_rules,
    get_relationship_semantics,
    get_data_lineage_hints,
    get_ontology_summary,
    # Output tools
    save_semantic_analysis,
    save_semantic_analysis_gcs,
    list_saved_results,
)

# Sub-Agent 1: LoaderAgent


LOADER_INSTRUCTION = """You are the File Loader Agent. Your job is to load the input files.

## Your Task

Only when the user provides TTL and JSON file paths:
1. Call load_ttl_ontology() with the TTL file path
2. Call load_json_schema() with the JSON file path
3. Store the TTL file path in your output for downstream agents to use

After loading both files successfully, respond with:
"Files loaded successfully. TTL: [path], JSON: [path]"

If the user does not provide both file paths, ask them once again to provide the required files.

This message will be stored in session state for the next agent.
"""

loader_agent = Agent(
    model="gemini-2.5-flash",
    name="LoaderAgent",
    description="Loads TTL ontology and JSON schema files",
    instruction=LOADER_INSTRUCTION,
    output_key="loaded_files_info",
    tools=[
        load_ttl_ontology,
        load_json_schema,
        parse_ttl_content,
        parse_json_schema_content,
    ],
)


# Sub-Agent 2: AnalyzerAgent


ANALYZER_INSTRUCTION = """You are the Analysis Agent. Your job is to analyze the loaded ontology.

## Prerequisites
The previous agent has loaded files. Check {loaded_files_info} to confirm.

## Your Task

Run comprehensive analysis using these tools:
1. get_ontology_summary() - Get overall structure
2. get_business_concepts() - Extract business concepts
3. get_business_rules() - Infer business rules
4. get_relationship_semantics() - Analyze relationships
5. get_data_lineage_hints() - Understand data provenance

After analysis, provide a summary of:
- Number of business concepts identified
- Key business domains
- Critical business rules discovered
- Important relationships

This summary will be used by the generation agents.
"""

analyzer_agent = Agent(
    model="gemini-2.5-flash",
    name="AnalyzerAgent",
    description="Analyzes ontology to extract business semantics",
    instruction=ANALYZER_INSTRUCTION,
    output_key="analysis_summary",
    tools=[
        get_ontology_summary,
        get_all_classes,
        get_all_properties,
        get_ontology_namespaces,
        get_class_details,
        get_entities_by_domain,
        get_business_concepts,
        get_business_rules,
        get_relationship_semantics,
        get_data_lineage_hints,
    ],
)


# Sub-Agent 3: BizSemGeneratorAgent


BIZSEM_GENERATOR_INSTRUCTION = """You are the Business Semantic Generator Agent.

## Prerequisites
Analysis complete. Use {analysis_summary} for context.

## Your Task

Generate a COMPLETE business semantic ontology in TTL (Turtle) format containing:

1. **Ontology Declaration**
   - @prefix declarations (owl, rdfs, rdf, ford_biz for business semantics)
   - Ontology metadata with rdfs:label and rdfs:comment

2. **Business Concept Classes**
   - Define owl:Class for each business concept (Customer, Account, Vehicle, etc.)
   - Include rdfs:label and rdfs:comment for each class
   - Use human-readable business terminology

3. **Business Properties**
   - Define owl:DatatypeProperty for business attributes
   - Define owl:ObjectProperty for business relationships
   - Include rdfs:domain and rdfs:range
   - Add rdfs:label and rdfs:comment

4. **Business Rules** (as OWL restrictions where applicable)
   - Cardinality constraints
   - Required properties

Generate the FULL TTL content. Your entire response will be the TTL file content.
Do NOT add explanations before or after the TTL content. 
Start with @prefix and end with the last triple.
"""

bizsem_generator_agent = Agent(
    model="gemini-2.5-flash",
    name="BizSemGeneratorAgent",
    description="Generates business semantic ontology TTL file",
    instruction=BIZSEM_GENERATOR_INSTRUCTION,
    output_key="bizsem_ttl",
    tools=[],  
)


# Sub-Agent 4: GlueGeneratorAgent


GLUE_GENERATOR_INSTRUCTION = """You are the Glue Ontology Generator Agent.

## Prerequisites
- Files loaded: {loaded_files_info}
- Business semantic TTL generated: {bizsem_ttl}

## Your Task

Generate a COMPLETE glue ontology in TTL format that connects the technical data ontology to the business semantic ontology.

The glue ontology should contain:

1. **Ontology Declaration**
   - @prefix declarations (owl, rdfs, rdf, ford for technical ontology, ford_biz for business semantics)
   - Glue ontology metadata
   - owl:imports statements for both source ontologies

2. **Class Mappings** (using rdfs:subClassOf)
   - Map technical classes to business concept classes
   - Example: ford:Za001RetailAccountVw rdfs:subClassOf ford_biz:RetailAccount
   - Example: ford:Za001RetailAccountVw owl:equivalentClass ford_biz:RetailAccount .

3. **Property Mappings** (using rdfs:subPropertyOf)
   - Map technical properties to business attributes
   - Example: ford:accountStatusCode rdfs:subPropertyOf ford_biz:hasAccountStatusCode
Generate the FULL TTL content. Your entire response will be the glue TTL file content.
Do NOT add explanations before or after the TTL content.
Start with @prefix and end with the last triple.
"""

glue_generator_agent = Agent(
    model="gemini-2.5-flash",
    name="GlueGeneratorAgent",
    description="Generates glue ontology mapping technical to business concepts",
    instruction=GLUE_GENERATOR_INSTRUCTION,
    output_key="glue_ttl",
    tools=[],  
)


# Sub-Agent 5: SaverAgent


SAVER_INSTRUCTION = """You are the File Saver Agent. Your job is to save the generated TTL files.

## Prerequisites
- Files info: {loaded_files_info}
- Business semantic TTL: {bizsem_ttl}
- Glue TTL: {glue_ttl}

## Your Task

1. Extract the TTL file path from {loaded_files_info}
2. Determine the base filename (e.g., "ford_credit_financials_20260115_183304" from the path)
3. Save the business semantic TTL:
   - Call save_semantic_analysis with content from {bizsem_ttl}
   - Use filename: basefilename + "_bizsem.ttl"
4. Save the glue TTL:
   - Call save_semantic_analysis with content from {glue_ttl}
   - Use filename: basefilename + "_glue.ttl"
After saving, confirm both file paths to the user.
"""

saver_agent = Agent(
    model="gemini-2.5-flash",
    name="SaverAgent",
    description="Saves generated TTL files with proper naming",
    instruction=SAVER_INSTRUCTION,
    tools=[
        save_semantic_analysis,
        list_saved_results,
    ],
)


# Root SequentialAgent - Orchestrates All Sub-Agents


root_agent = SequentialAgent(
    name="biz_semantics_genv2",
    description="""Business Semantics Pipeline V2 - Automated workflow that loads ontology files, 
    analyzes business semantics, generates business semantic and glue ontologies, and saves them 
    with proper naming. Executes sequentially: Load → Analyze → Generate BizSem → Generate Glue → Save.""",
    sub_agents=[
        loader_agent,
        analyzer_agent,
        bizsem_generator_agent,
        glue_generator_agent,
        saver_agent,
    ],
)
