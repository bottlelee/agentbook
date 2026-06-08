# Quality Checklist: LLM YAML to Python Converter

**Purpose**: Quality assessment of the LLM YAML-to-Python conversion feature spec
**Created**: 2026-06-08
**Feature**: specs/002-llms-yaml-convert/spec.md

**Note**: No NEEDS CLARIFICATION markers — all requirements are self-evident from the feature description. The user explicitly stated: "convert config/llms.yaml to crewai native python file."

## Implementation Complexity Assessment

**Overall**: Low

- **CLI surface**: Adding a new `agentbook llm` subcommand — follows existing `agentbook run`/`agentbook generate` patterns (1-2 files)
- **YAML parsing**: Same YAML pipeline already used by flows.yaml (reuse PyYAML)
- **Code generation**: Jinja2 templating already a dependency (reuse from existing flow generation)
- **Validation**: Basic schema validation — straightforward mapping of YAML keys to LLM constructor parameters
- **No runtime changes**: This is a conversion utility; doesn't modify execution logic

## Unclear Aspects / Open Questions

- **Output location for `--module` flag**: Should it generate alongside `src/` or in the project root by default? Reasonable default: same directory as the input YAML, or current working directory when outputting to stdout.
- **Field name mapping**: Should YAML keys like `api_key` and `base_url` be passed as-is to `LLM()` or mapped to `provider_api_key`/`provider_base_url` patterns? Decision: pass as-is; CrewAI's `LLM()` accepts these directly.
- **Validation strictness**: Should unknown YAML keys be silently ignored or generate warnings? Decision: warn on unknown keys to catch typos, but allow generation to proceed.

## Scoping Violations / Out-of-Scope Items

- **Also converting tasks.yaml or agents.yaml**: Not requested — the user specifically asked for `config/llms.yaml` only
- **Runtime LLM loading**: The converter generates static Python files; no runtime YAML parsing at CrewAI execution time is in scope
- **Web UI or interactive editor**: CLI-only conversion, no GUI
- **Auto-discovery of LLM names**: User explicitly names each LLM in the YAML — no scanning or inference

## Risk Items / Potential Pitfalls

- **API key exposure**: The generated Python may contain `api_key` values in plain text. Users should be encouraged to load API keys from environment variables. The converter should optionally support `$ENV_VAR` syntax in YAML values.
- **Breaking on LLM API changes**: The generated code depends on CrewAI's `LLM()` constructor signature; if upstream changes, the output breaks. Mitigation: the generated code is static Python meant to be inspected and tested.
- **Model naming confusion**: Users may use provider-specific model names (e.g., `gpt-4o` without provider prefix `openai/gpt-4o`). The converter should document expected format or auto-prefix common models.

## Recommended Next Steps

1. Implement the `agentbook llm` CLI command (FR-001) using the existing Click-based CLI structure
2. Define the LLM YAML schema with required vs optional fields (FR-004, FR-005)
3. Create the default Jinja2 template for LLM Python generation (FR-003, FR-008)
4. Add `--output` flag for file output (FR-007)
5. Add `--module` flag for module-level exports (FR-009)
6. Add `--template` flag for custom templates (User Story 3)
7. Add `.gitignore` entry for generated files if not already present
