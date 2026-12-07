# Usage comparison template

Compare the same task, agent version, model, browser backend, and input site with the skill off and on. Keep sign-in state and task success criteria equivalent. Record the numbers exposed by the platform; do not convert one vendor's credits into another vendor's tokens.

Save each run as JSON using the schema below:

```json
{
  "task_id": "form-fill-demo-01",
  "agent": "Agent name and version",
  "model": "Exact model identifier",
  "platform": "Platform or subscription",
  "skill_enabled": false,
  "success": true,
  "input_tokens": null,
  "output_tokens": null,
  "credits": null,
  "browser_calls": 0,
  "screenshots": 0,
  "captured_chars": 0
}
```

Use `skill_enabled: false` for baseline and `true` for the LeanBrowse run. Leave unavailable usage measures as `null`. `captured_chars` is a rough output-size proxy, not a token count. Run:

```sh
python3 scripts/compare_usage.py baseline.json with-skill.json
```

The helper rejects records from different tasks, models, agents, or platforms. It prints percentage change for available measures; positive “lower” values indicate less recorded usage, while negative results indicate an increase. Do not describe lower browser calls or text volume as lower credits unless the platform's actual credit logs also show that.

For a credible comparison, repeat several representative tasks and report each outcome, including failures and task success. A cost-saving run that failed to complete the task is not an equivalent result.
