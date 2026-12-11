# Plan: QA Chat-to-Jira Bug Draft Agent

## Goal

Build an n8n chat agent that helps a QA person turn informal, text-based bug notes into a clear, review-ready Jira bug ticket. The agent asks focused follow-up questions when required information is missing, then returns a formatted draft in the chat.

## Decisions confirmed

| Area | Decision |
|---|---|
| Initial ticket scope | Bug reports only |
| Chat entry point | n8n Chat Trigger |
| Jira action | Draft in chat only; do not create or update Jira issues |
| Input | Text only in the first version |
| Output language | English |
| Missing information | Ask focused follow-up questions before drafting |
| Ticket format | Repository bug-report template |
| Jira hosting | Jira Cloud, but no Jira connection is needed for this draft-only MVP |
| Jira project key and custom fields | Not yet known |

## MVP ticket format

Use the fields in the existing bug-report template:

1. **Title** - brief description of the observed problem.
2. **Environment** - only the environment details supplied by the QA person; ask if required details are missing.
3. **Severity** - based on observed impact and an agreed team rubric; do not guess a value.
4. **Steps to Reproduce** - numbered steps supported by the conversation.
5. **Expected Result** - based on the QA person's stated expectation or supplied requirements.
6. **Actual Result** - the observed behavior, without inferring root cause.
7. **Evidence Required** - list the evidence mentioned or available; do not claim attachments exist when input is text-only.

The agent must not invent facts, error messages, environments, root causes, or reproduction steps. It must distinguish unknown information from confirmed information and ask about contradictions rather than silently resolving them.

## Proposed conversation flow

1. **Intake:** The QA person describes the issue in their own words.
2. **Extract:** Identify the observed behavior, expected behavior, reproduction details, environment, impact, and any evidence mentioned.
3. **Check completeness:** Compare the collected information with the ticket fields. Determine which gaps block a useful and accurate ticket.
4. **Clarify:** Ask a short, prioritized set of follow-up questions in chat. Keep the existing context and incorporate the answers. Repeat only for remaining blocking gaps.
5. **Draft:** Once blocking gaps are resolved, return one clearly formatted bug-ticket draft.
6. **Review:** Invite the QA person to correct the draft. The agent may revise it, but must not submit it to Jira in this version.

For details the QA person cannot provide, state that clearly in the draft (for example, `Unknown` or `Needs clarification`) rather than filling the gap with an assumption. Do not generate a final draft while a blocking ambiguity remains.

## MVP workflow design

Implement a single n8n workflow:

`n8n Chat Trigger -> LLM conversation step with ticket-writing instructions and conversation context -> formatted draft or follow-up question -> chat response`

- Keep the prompt and output headings aligned with the repository bug-report template.
- Preserve conversation context across follow-up turns using the chat/session identifier supported by the chosen n8n setup.
- Keep the model/provider configurable through n8n credentials; never store secrets in the workflow export or this repository.
- Do not add Jira API credentials, Jira issue-creation nodes, or automatic submission in the MVP.
- Prefer a readable, structured response over a Jira-specific payload. Jira field mapping can be added later if issue creation is approved.

## Acceptance criteria

- Given sufficiently complete bug notes, the agent returns a draft with all seven template fields in the agreed order.
- Given missing required details, it asks focused follow-up questions instead of inventing details or prematurely presenting a complete-looking ticket.
- Given answers over multiple turns, it uses the answers in the draft and does not ask again for information already provided.
- Given contradictory details, it identifies the conflict and asks which value is correct.
- It does not infer a root cause, fabricate evidence, or claim that a Jira issue was created.
- It responds in English and handles bug reports only; requests for other ticket types are clearly out of MVP scope.
- The final draft is returned in chat and is not sent to Jira.

## Build and verification steps

1. Confirm the open team rules listed below, especially required details and severity.
2. Configure an n8n Chat Trigger and a model/provider credential in the n8n environment.
3. Add the ticket-writing instructions and multi-turn clarification flow.
4. Connect conversation context so follow-up answers update the same draft.
5. Test representative conversations:
   - Complete notes that should produce a draft.
   - Sparse notes that should trigger questions.
   - A follow-up answer that fills a missing field.
   - Conflicting expected/actual details that need clarification.
   - A request to guess the root cause or severity.
   - A request to create a Jira issue, which must be declined as out of MVP scope.
6. Review test outputs against the acceptance criteria before sharing the agent with the QA person.

## Risks and safeguards

| Risk | Safeguard |
|---|---|
| The model fills gaps with plausible but unsupported details | Explicit evidence-only instructions; ask questions or mark unknowns |
| A severity label does not match the team's process | Agree on the severity rubric before using labels |
| Multi-turn context is lost | Test context retention in the deployed n8n chat configuration |
| QA notes contain sensitive information | Confirm data handling, provider retention, and access controls before rollout |
| Users assume a draft was filed in Jira | State in the response that it is a draft and no Jira issue was created |

## Decisions to confirm before implementation

These are not specified by the current materials. Use the team's answers rather than defaults when finalizing behavior:

1. **Severity rubric:** What labels are allowed (for example, Blocker/Critical/Major/Minor), and what impact criteria map to each? Should the agent ask for impact details whenever it cannot confidently apply the rubric?
2. **Required environment details:** Which environment fields are mandatory (browser/device, OS, app/build version, account/tenant, test/staging/production)?
3. **Blocking fields:** Which fields must be known before a useful draft can be produced? A reasonable starting point is actual result and enough reproduction detail to understand the issue, but the QA team should confirm.
4. **Jira formatting conventions:** Does the team require a specific title prefix, priority, component, labels, or a particular description layout beyond the repository template?
5. **n8n/model deployment:** Where will n8n run, and which approved LLM/provider should process QA notes?
6. **Data handling:** Are there rules for retaining chat history or entering customer, account, or production data into the selected model?
7. **Evidence support:** The MVP is text-only. Should screenshots/log uploads be a later phase?
8. **Future Jira integration:** If direct issue creation is wanted later, should the agent create only after an explicit confirmation, and which Jira project/issue fields must it populate?

## Future phase (not part of MVP)

After the draft-only flow is accepted, consider Jira Cloud integration as a separate phase. That phase should define project and required-field mappings, permissions, duplicate handling, and an explicit human confirmation step before creating an issue. Do not add this integration until those requirements are agreed.
