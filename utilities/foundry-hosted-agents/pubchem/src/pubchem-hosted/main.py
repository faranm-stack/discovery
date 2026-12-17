"""PubChem as a Microsoft Foundry hosted agent (example).

The catalog's agents/pubchem is a prompt agent whose tool is a Discovery container. Foundry prompt agents
cannot run that container, so this example packages the agent's logic as a hosted agent instead:
the model runs in Foundry, and the PubChem lookup runs inside this agent's own sandbox as a function tool.

Based on the hello-world bring-your-own Responses sample in microsoft-foundry/foundry-samples.
"""
import asyncio
import json
import os

from azure.ai.agentserver.responses import (
    CreateResponse,
    ResponseContext,
    ResponsesAgentServerHost,
    TextResponse,
)
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from pubchem_tool import TOOL, lookup_compound

INSTRUCTIONS = (
    'You are the PubChem agent. Answer questions about chemical compounds by calling lookup_compound. '
    'Report only values the tool returned, and say which identifier you looked up. '
    'If the lookup fails, say so; never fill in values from memory.'
)
MAX_TOOL_ROUNDS = 5

_responses = AIProjectClient(
    endpoint=os.environ['FOUNDRY_PROJECT_ENDPOINT'], credential=DefaultAzureCredential()
).get_openai_client().responses
_model = os.environ['AZURE_AI_MODEL_DEPLOYMENT_NAME']

app = ResponsesAgentServerHost()


def run_agent(user_input):
    """Model and tool loop: let the model call lookup_compound until it gives a final answer."""
    items = [{'role': 'user', 'content': user_input}]
    for _ in range(MAX_TOOL_ROUNDS):
        response = _responses.create(model=_model, instructions=INSTRUCTIONS, input=items, tools=[TOOL], store=False)
        calls = [o for o in response.output if o.type == 'function_call']
        if not calls:
            return response.output_text
        items += response.output
        for call in calls:
            args = json.loads(call.arguments or '{}')
            result = lookup_compound(args.get('identifier', ''), args.get('namespace', ''))
            items.append({'type': 'function_call_output', 'call_id': call.call_id, 'output': json.dumps(result)})
    return 'Stopped after too many tool calls without a final answer.'


@app.response_handler
async def handler(request: CreateResponse, context: ResponseContext, _cancellation_signal: asyncio.Event):
    user_input = await context.get_input_text() or ''
    reply = await asyncio.get_running_loop().run_in_executor(None, run_agent, user_input)
    return TextResponse(context, request, text=reply)


if __name__ == '__main__':
    app.run()
