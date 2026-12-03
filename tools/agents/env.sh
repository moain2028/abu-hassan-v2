# source tools/agents/env.sh — loads LLM proxy credentials from ~/.genspark_llm.yaml (never committed)
_gs() { python3 -c "import yaml,os;print(yaml.safe_load(open(os.path.expanduser('~/.genspark_llm.yaml')))['openai']['$1'])"; }
export GS_LLM_API_KEY="${OPENAI_API_KEY:-${GSK_API_KEY:-$(_gs api_key)}}"
export GS_LLM_BASE_URL="${OPENAI_BASE_URL:-$(_gs base_url)}"
export OPENCODE_CONFIG="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/opencode.json"
