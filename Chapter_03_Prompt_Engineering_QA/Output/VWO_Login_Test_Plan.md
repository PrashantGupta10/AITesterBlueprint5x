# VWO Login Module — Functional Test Plan

| Field | Value |
|---|---|
| Test Plan ID | VWO-LOGIN-TP-001 |
| Title | VWO Login Module Functional Test Plan |
| Status | Draft — based only on the requirements supplied in `STAR.md` |
| Target | `https://app.vwo.com/` |

## Objective

Verify that registered users can access the application with valid credentials, that invalid credentials do not grant access, that email and password are mandatory, and that successful login opens the authenticated dashboard.

## Scope

### In scope

- Login using valid registered-user credentials.
- Rejection of invalid credentials.
- Required-field behavior when email, password, or both are missing.
- Access to the authenticated dashboard after successful login.

### Out of scope

- Password creation, reset, or recovery.
- MFA, SSO, social login, or other authentication methods.
- Password complexity, email-format rules, lockout, rate limits, CAPTCHA, or exact error-message content.
- Session duration, logout, and persistence behavior.
- Security, performance, compatibility, accessibility, and broader dashboard functionality.

These items are outside scope because the supplied requirements do not define them.

## Test Approach

- Perform functional, black-box checks against an approved non-production environment wherever available.
- Use a dedicated test account and controlled test data. Do not use personal or production credentials.
- Observe whether access is granted and whether successful authentication leads to the authenticated dashboard.
- For required fields, verify that leaving each field empty and leaving both empty does not result in authenticated access. The exact validation presentation is unspecified.
- Record actual behavior, environment, browser, test data reference (not secrets), result, and evidence for each execution.
- Do not perform account-changing, brute-force, load, or other security testing as part of this plan.
- Proposed execution recommendation: run each scenario at least once per supported browser/configuration selected by the project team. The supported browser matrix is not specified.

## Test Scenarios

| ID | Priority | Scenario | Preconditions / Test Data | Steps | Expected Result |
|---|---|---|---|---|---|
| VWO-LOGIN-001 | High | Login with valid registered-user credentials | Active registered test account; valid email and password | 1. Open the login page. 2. Enter the valid email and password. 3. Submit the form. | User is authenticated and the authenticated dashboard opens. |
| VWO-LOGIN-002 | High | Login with an invalid email and valid password | A test email that is not valid for authentication; valid password test value | 1. Open the login page. 2. Enter the invalid email and a password. 3. Submit the form. | Access is not granted. Exact feedback is **Requires clarification**. |
| VWO-LOGIN-003 | High | Login with a valid email and invalid password | Registered test email; incorrect password test value | 1. Open the login page. 2. Enter the registered email and incorrect password. 3. Submit the form. | Access is not granted. Exact feedback is **Requires clarification**. |
| VWO-LOGIN-004 | High | Login with both credentials invalid | Non-authenticating email and password test values | 1. Open the login page. 2. Enter both values. 3. Submit the form. | Access is not granted. Exact feedback is **Requires clarification**. |
| VWO-LOGIN-005 | High | Submit with email empty | Valid password test value | 1. Open the login page. 2. Leave email empty. 3. Enter a password. 4. Submit. | Email is treated as mandatory; authenticated access is not granted. How the required field is indicated is **Requires clarification**. |
| VWO-LOGIN-006 | High | Submit with password empty | Registered test email | 1. Open the login page. 2. Enter the email. 3. Leave password empty. 4. Submit. | Password is treated as mandatory; authenticated access is not granted. How the required field is indicated is **Requires clarification**. |
| VWO-LOGIN-007 | High | Submit with both fields empty | None | 1. Open the login page. 2. Leave email and password empty. 3. Submit. | Both fields are treated as mandatory; authenticated access is not granted. Validation presentation is **Requires clarification**. |
| VWO-LOGIN-008 | High | Confirm dashboard access after successful login | Active registered test account; valid credentials | 1. Complete a successful login. 2. Observe the destination and authenticated state. | The authenticated dashboard opens. Dashboard-specific content and URL are **Requires clarification**. |
| VWO-LOGIN-009 | Medium | Verify invalid attempts do not open the dashboard | Invalid credential combination | 1. Submit invalid credentials. 2. Observe the resulting page and access state. | User remains unauthenticated and is not granted dashboard access. Exact recovery path and feedback are **Requires clarification**. |

### Boundary scenarios

The supplied requirements support empty-field checks but do not define input-length limits, whitespace handling, email syntax, case sensitivity, Unicode handling, or password boundaries. Those boundary cases should not be assigned pass/fail expectations until the corresponding rules are confirmed.

## Environment and Test Data

### Environment needs

- An approved test or staging deployment of the VWO login module.
- A supported browser and operating-system matrix, to be confirmed by the project team.
- Network access to the test environment.
- A means to verify whether authentication succeeded and whether the dashboard opened.

The supplied target is the public URL. Authorization to run tests against production was not provided; use of production for test execution is therefore **Requires clarification**. Prefer an approved non-production environment.

### Test data

- One active registered test account with valid credentials, managed securely.
- Invalid email/password combinations that are known not to authenticate.
- Empty email and/or password values.

Do not store real passwords in this plan or in test evidence. Credential provisioning and account ownership are **Requires clarification**.

## Entry Criteria

- The target environment and test window are approved.
- The login page is available.
- A dedicated active test account and invalid test data are provisioned.
- The expected authenticated dashboard destination or observable success condition is identified.
- Test execution and evidence-handling permissions are confirmed.

These entry criteria are recommendations.

## Exit Criteria

**Recommended criteria:**

- All in-scope scenarios have been executed or explicitly marked blocked.
- No unresolved critical or high-severity failure prevents the required login behavior.
- Results and evidence are recorded without exposing credentials.
- Any unspecified behavior or blocked scenario is documented for clarification.

Severity definitions, required pass percentage, and defect disposition policy are **Requires clarification**.

## Deliverables

- This functional test plan.
- An execution record containing scenario ID, environment, browser, result, timestamp, and non-sensitive evidence reference.
- Defect reports for observed failures, containing only verified facts; root cause and unobserved behavior must remain explicitly unknown.
- A list of open questions and decisions required before expanding coverage.

## Risks and Open Questions

| ID | Open question / risk | Impact |
|---|---|---|
| OQ-01 | Is `https://app.vwo.com/` an approved target for test execution, or should a non-production URL be used? | Testing without authorization could affect real accounts or production service. |
| OQ-02 | What browser and operating-system configurations are supported and required? | Coverage cannot be finalized. |
| OQ-03 | What are the exact expected messages or visual indicators for invalid credentials and missing fields? | Assertions can verify no access, but not exact feedback. |
| OQ-04 | What constitutes the authenticated dashboard (expected URL, title, or other observable marker)? | A reliable dashboard assertion cannot be specified precisely. |
| OQ-05 | What email-format, whitespace, case-sensitivity, and input-length rules apply? | Additional boundary scenarios lack expected outcomes. |
| OQ-06 | What test account provisioning and credential-handling process should be used? | Valid-login execution may be blocked or credentials may be mishandled. |
| OQ-07 | What are the severity definitions, exit thresholds, and defect triage expectations? | Release readiness cannot be measured consistently. |

