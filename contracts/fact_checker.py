# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
import genlayer as gl
import json


class FactChecker(gl.Contract):
def __init__(self):
        pass
    @gl.public.write
    def verify_claim(self, claim: str) -> str:

        search_url = (
            "https://www.google.com/search?q="
            + claim.replace(" ", "+")
        )

        def check_claim():
            web_data = gl.nondet.web.render(
                search_url,
                mode="text"
            )

            prompt = f"""
You are a careful fact checker.

Claim:
{claim}

Web information:
{web_data[:10000]}

Decide whether the claim is:
TRUE, FALSE, or UNCERTAIN.

Return JSON only:
{{
  "label": "TRUE",
  "explanation": "Short explanation based on the available information."
}}

The label must be exactly TRUE, FALSE, or UNCERTAIN.
"""

            result = gl.nondet.exec_prompt(
                prompt,
                response_format="json"
            )

            return json.dumps(result, sort_keys=True)

        result = gl.eq_principle.prompt_comparative(
            check_claim,
            principle="The label must be exactly the same and the explanation must have the same meaning."
        )

        return result

    @gl.public.view
    def project_info(self) -> str:
        return "GenLayer AI Fact Checker"
