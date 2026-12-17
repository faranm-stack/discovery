# PubChem as a Foundry hosted agent (example)

This is an example, not a supported catalog agent. It shows what it takes to run a catalog agent as a
[Microsoft Foundry hosted agent](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agents).

## Why a hosted agent

Catalog agents such as [agents/pubchem](../../../agents/pubchem/agent.yaml) are written as `kind: prompt`
agents. Their tools run in Discovery tool containers, and Foundry prompt agents can't run those containers.
A hosted agent is your own code in Foundry's sandbox, so the tool can run there:

| Piece | Catalog prompt agent | This hosted agent |
|---|---|---|
| Instructions | `agent.yaml` | `INSTRUCTIONS` in `main.py` |
| Model | Discovery model | Foundry model deployment (`AZURE_AI_MODEL_DEPLOYMENT_NAME`) |
| Tool | Container in `tools/PubChem` | `lookup_compound` in `pubchem_tool.py`, called as a function tool |
| Hosting | Discovery Services | Foundry Agent Service: endpoint, identity and scaling |

## Files

- `azure.yaml`: the `azd` service definition (code deploy, Python 3.13, Responses protocol).
- `src/pubchem-hosted/main.py`: the agent. It runs a model and tool loop and returns the final answer.
- `src/pubchem-hosted/pubchem_tool.py`: one read-only PubChem PUG REST lookup.
- `src/pubchem-hosted/test_pubchem_tool.py`: offline tests for the tool.

## Run it

You need `azd` 1.37 or later with `azd ext install microsoft.foundry`, plus a Foundry project and a model
deployment. Deploying creates Azure resources and costs money.

```
cd utilities/foundry-hosted-agents/pubchem
azd ai agent init -m azure.yaml      # pick the Foundry project and model deployment
azd ai agent run                     # local test on http://localhost:8088
azd ai agent invoke --local "Look up CID 702: formula and SMILES"
azd deploy                           # deploy to Foundry Agent Service
```

## Status

- The offline tool tests pass.
- The agent hasn't been run against a Foundry project yet.
