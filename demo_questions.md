# Complex Demo Questions for Synapse Webbotify

These questions are designed to demonstrate the bot's ability to retrieve specific, long-tail information, synthesize data from multiple pages, and understand technical documentation.

## Technical & Developer Focused
1.  **API Rate Limiting & Schema**
    *   *Question:* "I'm building a custom integration. What are the global rate limits for the GraphQL API, and can you show me the exact JSON structure of an error response?"
    *   *Why it's complex:* Requires digging into the [docs/api.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/api.html) page for specific numbers (rate limits) and code block content (JSON examples).

2.  **Git Automation Logic**
    *   *Question:* "I want to link a PR without closing the issue. What specific 'magic words' should I use in my commit message, and how does this differ from using 'Fixes <ID>'?"
    *   *Why it's complex:* Tests understanding of the nuanced "Link vs Close" logic in [docs/git-integration.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/git-integration.html).

3.  **Advanced Workflow Configuration**
    *   *Question:* "We need a strict triage process. How can I set up a workflow that forces all new issues from external tools like Sentry into a specific 'Triage' state before they reach the Backlog?"
    *   *Why it's complex:* combining workflow customization with specific use cases mentioned in [docs/workflows.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/workflows.html).

## Product & Process Logic
4.  **Cycle Velocity Math**
    *   *Question:* "How exactly does Synapse calculate cycle velocity? Does it use a rolling average of the last 3 sprints, and how are incomplete 'rollover' issues weighted?"
    *   *Why it's complex:* Asks for the specific algorithm/logic defined in [docs/cycles.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/cycles.html), not just a general definition.

5.  **Cross-Team Dependencies**
    *   *Question:* "If I have a blocking issue in the 'Infrastructure' team, how will that affect the Gantt view visualization for a dependent milestone in the 'Mobile App' project?"
    *   *Why it's complex:* Tests the [docs/roadmaps.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/roadmaps.html) content regarding dependency visualization and cross-team linking.

6.  **Migration Data Fidelity**
    *   *Question:* "We are migrating 5,000 issues from Jira. Will the Import Wizard preserve our attachment history and comment timestamps, and how do you handle status mapping?"
    *   *Why it's complex:* Verifies specific details about the migration process found in [docs/index.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/index.html) (Getting Started).

## Security, Permissions & Compliance
7.  **Enterprise Security Specs**
    *   *Question:* "For our security audit, I need to know your specific encryption standards for data at rest and in transit. Also, do you support DPA signing for GDPR compliance?"
    *   *Why it's complex:* Synthesizes information from `legal/security.html` (encryption standards like AES-256) and `legal/dpa.html`.

8.  **Role-Based Access Control (RBAC)**
    *   *Question:* "What is the exact difference between a 'Member' and a 'Guest' regarding billing permissions and visibility of private projects?"
    *   *Why it's complex:* distinct comparison of specific capabilities from the table in [docs/teams.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/teams.html).

9.  **SSO & Provisioning**
    *   *Question:* "Does the Pro plan include SAML SSO, or is that Enterprise only? Also, if I remove a user from Okta, how specifically does SCIM handle their active sessions?"
    *   *Why it's complex:* Cross-references [pricing.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/pricing.html) (plan features) with [docs/teams.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/teams.html) (technical SCIM details).

## Power User Capabilities
10. **Keyboard Efficiency**
    *   *Question:* "I want to be keyboard-only. What is the sequence to quickly navigate to 'My Issues', then bulk-select three issues, and change their cycle assignment without touching the mouse?"
    *   *Why it's complex:* Requires combining multiple distinct shortcuts from [docs/shortcuts.html](file:///Users/ritesh.thawkar/Ritesh/lawa-webbotify-project/demo_site/docs/shortcuts.html) (Navigation `G`+`M`, Multi-select `Shift`+`↑`, Change Cycle `Shift`+`C`).
