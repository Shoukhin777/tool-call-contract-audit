# Tool Call Contract Audit

Created and owned by Shoukhin.

Validate a proposed structured AI tool call against explicit named tools, required arguments and exact scalar type contracts without executing anything.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "tools": [
    {
      "name": "sample-summary",
      "parameters": {
        "limit": {
          "type": "integer",
          "required": true
        },
        "verbose": {
          "type": "boolean",
          "required": false
        }
      }
    }
  ],
  "call": {
    "name": "sample-summary",
    "arguments": {
      "limit": 10
    }
  }
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the supplied inventory passed, 1 means findings, and 2 means invalid input.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Tool declarations with unique names and parameter maps of scalar type and required flag, plus a proposed tool name and argument object. |
| Output | Allowlisted contract match or bounded reason codes for unknown tool, missing, unexpected or mistyped arguments; no values echoed. |
| Limitations | Pure structural validation only, not authorization or safe-execution certification. Does not validate argument semantics, nested objects, paths, approvals, tool identity or side effects. Execution must be separately authorized. |

Use synthetic or authorized inputs. Review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#AiAgents #ToolCalling #ContractTesting #Automation #Validation #Python #UnlimitedbdLabs #OpenSource #OfflineTools

## License
MIT. See LICENSE.
