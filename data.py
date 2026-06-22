"""Open Knowledge & Data Formats Directory — curated registry.

A catalog of **open formats and specifications** for representing, exchanging,
and feeding knowledge/data to AI systems: LLM-context conventions, semantic-web
/ linked-data formats, API description languages, serialization formats,
tabular/columnar formats, ML artifact formats, and web syndication.

Every entry is an open, publicly documented spec (no proprietary formats are
listed). Each records: name, steward (the body that maintains it), category, the
official spec/site URL, an `open` flag, a status (standard body or license), and
a short note. Curation favors accuracy — entries link the official specification.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    llm_context = "llm_context"
    semantic_web = "semantic_web"
    api_schema = "api_schema"
    serialization = "serialization"
    tabular_columnar = "tabular_columnar"
    ml_artifact = "ml_artifact"
    syndication = "syndication"

    @property
    def label(self) -> str:
        return {
            "llm_context": "LLM Context Formats",
            "semantic_web": "Semantic Web & Linked Data",
            "api_schema": "API Description & Schema",
            "serialization": "Serialization & Markup",
            "tabular_columnar": "Tabular & Columnar",
            "ml_artifact": "ML Dataset & Artifact Formats",
            "syndication": "Syndication & Discovery",
        }[self.value]


@dataclass(frozen=True)
class Format:
    name: str
    steward: str
    category: Category
    url: str               # official spec / homepage
    open: bool             # an open, publicly documented spec
    status: str            # standard body / license / "Open spec" (or "Proprietary")
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, open knowledge/data formats (links to official specs).
# ---------------------------------------------------------------------------
FORMATS: list[Format] = [
    # --- LLM context formats ---
    Format("llms.txt", "Answer.AI / llmstxt.org", Category.llm_context,
           "https://llmstxt.org", True, "Open spec",
           note="Proposes a /llms.txt file giving LLMs curated, markdown site content.",
           tags=("llm", "website", "new")),
    Format("CommonMark (Markdown)", "CommonMark", Category.llm_context,
           "https://commonmark.org", True, "Open spec",
           note="Standardized Markdown — the de-facto text format for prompts & context.",
           tags=("markdown", "text")),

    # --- Semantic web & linked data ---
    Format("JSON-LD", "W3C", Category.semantic_web,
           "https://www.w3.org/TR/json-ld11/", True, "W3C Recommendation",
           note="JSON-based serialization for Linked Data.",
           tags=("linked-data", "json")),
    Format("schema.org", "Schema.org", Category.semantic_web,
           "https://schema.org", True, "Open / community",
           note="Shared vocabulary for structured data on the web.",
           tags=("vocabulary", "seo")),
    Format("RDF", "W3C", Category.semantic_web,
           "https://www.w3.org/RDF/", True, "W3C Recommendation",
           note="Graph data model of subject–predicate–object triples.",
           tags=("graph", "triples")),
    Format("Turtle", "W3C", Category.semantic_web,
           "https://www.w3.org/TR/turtle/", True, "W3C Recommendation",
           note="Terse, human-readable syntax for RDF triples.",
           tags=("rdf", "syntax")),
    Format("OWL", "W3C", Category.semantic_web,
           "https://www.w3.org/OWL/", True, "W3C Recommendation",
           note="Web Ontology Language for rich, reasoning-ready ontologies.",
           tags=("ontology", "reasoning")),
    Format("SKOS", "W3C", Category.semantic_web,
           "https://www.w3.org/TR/skos-reference/", True, "W3C Recommendation",
           note="Model for taxonomies, thesauri and controlled vocabularies.",
           tags=("taxonomy", "vocabulary")),

    # --- API description & schema ---
    Format("OpenAPI", "OpenAPI Initiative (Linux Foundation)", Category.api_schema,
           "https://www.openapis.org", True, "Open spec",
           note="Standard description for REST APIs (formerly Swagger).",
           tags=("rest", "api")),
    Format("AsyncAPI", "AsyncAPI Initiative (Linux Foundation)", Category.api_schema,
           "https://www.asyncapi.com", True, "Open spec (Apache-2.0)",
           note="Description format for event-driven / asynchronous APIs.",
           tags=("events", "api")),
    Format("JSON Schema", "JSON Schema", Category.api_schema,
           "https://json-schema.org", True, "Open spec (IETF)",
           note="Vocabulary to annotate and validate JSON documents.",
           tags=("validation", "json")),

    # --- Serialization & markup ---
    Format("JSON", "ECMA / IETF", Category.serialization,
           "https://www.json.org", True, "ECMA-404 / RFC 8259",
           note="Ubiquitous lightweight data-interchange format.",
           tags=("interchange", "text")),
    Format("YAML", "YAML", Category.serialization,
           "https://yaml.org", True, "Open spec",
           note="Human-friendly data serialization (configs, prompts).",
           tags=("config", "text")),
    Format("Protocol Buffers", "Google", Category.serialization,
           "https://protobuf.dev", True, "BSD-3-Clause",
           note="Compact, schema-driven binary serialization.",
           tags=("binary", "schema")),
    Format("XML", "W3C", Category.serialization,
           "https://www.w3.org/XML/", True, "W3C Recommendation",
           note="Extensible Markup Language for documents and data.",
           tags=("markup", "documents")),

    # --- Tabular & columnar ---
    Format("CSV", "IETF", Category.tabular_columnar,
           "https://www.rfc-editor.org/rfc/rfc4180", True, "IETF RFC 4180",
           note="Comma-separated values — the universal tabular format.",
           tags=("tabular", "text")),
    Format("Apache Parquet", "Apache Software Foundation", Category.tabular_columnar,
           "https://parquet.apache.org", True, "Apache-2.0",
           note="Columnar storage format for analytics and ML at scale.",
           tags=("columnar", "analytics")),
    Format("Apache Arrow", "Apache Software Foundation", Category.tabular_columnar,
           "https://arrow.apache.org", True, "Apache-2.0",
           note="In-memory columnar format for zero-copy analytics.",
           tags=("columnar", "in-memory")),
    Format("Apache Avro", "Apache Software Foundation", Category.tabular_columnar,
           "https://avro.apache.org", True, "Apache-2.0",
           note="Row-oriented binary format with schema evolution.",
           tags=("row", "schema-evolution")),

    # --- ML dataset & artifact formats ---
    Format("Safetensors", "Hugging Face", Category.ml_artifact,
           "https://github.com/huggingface/safetensors", True, "Apache-2.0",
           note="Safe, fast format for storing model tensors/weights.",
           tags=("weights", "tensors")),
    Format("GGUF", "ggml / llama.cpp", Category.ml_artifact,
           "https://github.com/ggerganov/llama.cpp", True, "MIT",
           note="Binary format for distributing quantized LLMs (llama.cpp).",
           tags=("quantized", "llm")),
    Format("Croissant", "MLCommons", Category.ml_artifact,
           "https://github.com/mlcommons/croissant", True, "Open spec",
           note="Metadata format describing ML-ready datasets.",
           tags=("dataset", "metadata")),
    Format("Frictionless Data", "Open Knowledge Foundation", Category.ml_artifact,
           "https://frictionlessdata.io", True, "Open spec",
           note="Data Package specs for describing & validating datasets.",
           tags=("dataset", "data-package")),

    # --- Syndication & discovery ---
    Format("RSS", "RSS Advisory Board", Category.syndication,
           "https://www.rssboard.org/rss-specification", True, "Open spec",
           note="Web feed format for syndicating content updates.",
           tags=("feed", "syndication")),
    Format("Atom", "IETF", Category.syndication,
           "https://www.rfc-editor.org/rfc/rfc4287", True, "IETF RFC 4287",
           note="Web feed format and publishing protocol (alternative to RSS).",
           tags=("feed", "syndication")),
    Format("Sitemaps", "sitemaps.org", Category.syndication,
           "https://www.sitemaps.org", True, "Open spec",
           note="XML format listing site URLs for crawlers and agents.",
           tags=("crawling", "discovery")),
]
