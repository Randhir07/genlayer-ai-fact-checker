import genlayer as gl


class FactChecker(gl.contract.Contract):

    @gl.public.write
    def verify_claim(self, claim: str) -> str:
        search_url = (
            "https://www.google.com/search?q="
            + claim.replace(" ", "+")
        )

        def check_claim():
            source = gl.nondet.web.render(
                search_url,
                mode="text"
            )

            prompt = f"""
You are a careful fact checker.

Claim:
{claim}

Information found on the web:
{source[:12000]}

Evaluate the claim using the available information.

Return ONLY one of these three labels:
TRUE
FALSE
UNCERTAIN

Then provide a short explanation.

Format exactly:
LABEL | EXPLANATION
"""

            return gl.nondet.exec_prompt(prompt)

        result = gl.eq_principle.prompt_comparative(
            check_claim,
            "The final verification label must be consistent."
        )

        return result


    @gl.public.view
    def project_info(self) -> str:
        return "GenLayer AI Fact Checker"
