import json

from ollama import chat

from src.models import FailureAnalysis, FailureResult, ToolSelection
from src.prompts import FAILURE_TRIAGE_PROMPT, TOOL_SELECTION_PROMPT
from src.tools import load_failure, lookup_owner, lookup_runbook, lookup_known_issue, TOOLS


class FailureTriageAgent:

    def __init__(self, model="qwen2.5:latest"):
        self.model = model


    def _generate(self, prompt: str, content: str) -> str:
        response = chat(
            model=self.model,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": content}
            ]
        )

        return response.message.content


    def _select_tools(self, analysis: FailureAnalysis) -> ToolSelection:
        payload = json.dumps({
            "failure_type": analysis.failure_type,
            "probable_cause": analysis.probable_cause
        })

        return ToolSelection.model_validate(json.loads(self._generate(TOOL_SELECTION_PROMPT, payload)))


    def analyze(self, failure_file: str) -> FailureResult:
        failure_txt = load_failure(failure_file)

        try:
            analysis = FailureAnalysis.model_validate(json.loads(self._generate(FAILURE_TRIAGE_PROMPT,failure_txt)))

            selection = self._select_tools(analysis)
            print(f"[DEBUG] Selected tools: {selection.tools}")

            tool_results = {}

            for tool_name in selection.tools:
                tool = TOOLS[tool_name]
                if tool_name == "lookup_known_issue":
                    arg = failure_txt
                else:
                    arg = analysis.failure_type
                tool_results[tool_name] = tool(arg)


            return FailureResult(
                analysis=analysis,
                suggested_owner=tool_results.get("lookup_owner"),
                runbook=tool_results.get("lookup_runbook"),
                known_issue=tool_results.get("lookup_known_issue"),
                knowledge=tool_results.get("lookup_knowledge")
            )

        except Exception as e:
            raise RuntimeError(f"Failed to analyze failure: {e}")